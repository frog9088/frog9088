#!/usr/bin/env python3
"""Generate dark-mode GitHub commit activity SVG and 4-card KPI strip SVG."""

from __future__ import annotations

import json
import os
import subprocess
import urllib.request
from datetime import date, timedelta
from html import escape
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "frog9088")
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ACTIVITY_OUT = ASSETS_DIR / "github-activity.svg"
KPI_OUT = ASSETS_DIR / "kpi-strip.svg"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC) {
      nodes {
        name
        isFork
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""

VIEWER_QUERY = """
query {
  viewer {
    login
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER) {
      nodes {
        name
        isFork
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""

INCLUDED_FORKS = {"codex-island"}


def fetch_graphql() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps(
            {"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "frog9088-profile-stats",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["data"]["user"]

    raw = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={VIEWER_QUERY}"],
        text=True,
        timeout=20,
    )
    return json.loads(raw)["data"]["viewer"]


def fetch_ai_summary() -> dict:
    url = f"https://raw.githubusercontent.com/{USERNAME}/ai-usage-grass/main/data/summary.json"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "frog9088-profile-stats"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return {}


def format_tokens(n: int) -> str:
    if n >= 1_000_000_000:
        return f"{n / 1_000_000_000:.2f}B"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)


def compute_streaks(days: list[dict]) -> tuple[int, int]:
    active = {d["date"] for d in days if d["contributionCount"] > 0}
    if not active:
        return 0, 0
    parsed = sorted(date.fromisoformat(s) for s in active)
    longest = run = 0
    prev: date | None = None
    for d in parsed:
        if prev and (d - prev) == timedelta(days=1):
            run += 1
        else:
            run = 1
        longest = max(longest, run)
        prev = d

    latest = max(date.fromisoformat(d["date"]) for d in days)
    cursor = latest
    if cursor.isoformat() not in active:
        cursor = cursor - timedelta(days=1)
    current = 0
    while cursor.isoformat() in active:
        current += 1
        cursor -= timedelta(days=1)
    return current, longest


def level_for(count: int, non_zero: list[int]) -> int:
    if count <= 0:
        return 0
    if len(non_zero) < 4:
        return min(4, count)
    rank = sum(1 for v in non_zero if v <= count) / len(non_zero)
    if rank < 0.25:
        return 1
    if rank < 0.55:
        return 2
    if rank < 0.82:
        return 3
    return 4


def render_kpi_svg(user_data: dict, ai_summary: dict) -> str:
    cal = user_data["contributionsCollection"]["contributionCalendar"]
    total_contribs = cal["totalContributions"]
    all_days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    gh_streak, _ = compute_streaks(all_days)

    ai_tokens = int(ai_summary.get("totalTokens", 0))
    ai_active = int(ai_summary.get("activeDays", 0))
    ai_streak = int(ai_summary.get("currentStreak", gh_streak))
    ai_year = ai_summary.get("year", date.today().year)
    provider_count = len([v for v in (ai_summary.get("providers") or {}).values() if v > 0]) or 3

    cards = [
        ("#E07A5F", f"AI TOKENS ({ai_year})", format_tokens(ai_tokens) if ai_tokens else "—", f"{provider_count} providers tracked"),
        ("#10B981", "ACTIVE STREAK", f"{ai_streak}d", f"{ai_active} active days YTD" if ai_active else f"{gh_streak}d GitHub streak"),
        ("#58A6FF", "GITHUB (12M)", f"{total_contribs}", "commits & contributions"),
        ("#B69CFF", "RESEARCH & SW", "KBS · ASK", "Co-1st Author · SW Reg."),
    ]

    width = 775
    height = 76
    gap = 11
    card_w = (width - gap * 3) / 4

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Profile Metrics">',
    ]
    for idx, (accent, label, value, sub) in enumerate(cards):
        x = idx * (card_w + gap)
        parts.append(
            f'  <g transform="translate({x:.2f}, 0)">'
            f'<rect width="{card_w:.2f}" height="{height}" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1"/>'
            f'<rect x="14" y="1" width="38" height="2.5" rx="1.25" fill="{accent}"/>'
            f'<text x="14" y="21" fill="#8b949e" font-size="9.5" font-weight="600" letter-spacing="0.6" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">{escape(label)}</text>'
            f'<text x="14" y="47" fill="#f0f6fc" font-size="21" font-weight="700" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">{escape(value)}</text>'
            f'<text x="14" y="64" fill="{accent}" fill-opacity="0.88" font-size="10" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{escape(sub)}</text>'
            f"</g>"
        )
    parts.append("</svg>\n")
    return "\n".join(parts)


def render_activity_svg(user_data: dict) -> str:
    cal = user_data["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    all_days = [d for w in weeks for d in w["contributionDays"]]
    non_zero = sorted(d["contributionCount"] for d in all_days if d["contributionCount"] > 0)
    total_contribs = cal["totalContributions"]
    active_days = len(non_zero)
    current_streak, _ = compute_streaks(all_days)

    excluded = {"Jupyter Notebook", "HTML", "CSS", "Makefile", "Shell", "Dockerfile", "MDX"}
    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for repo in user_data["repositories"]["nodes"]:
        if repo.get("isFork") and repo.get("name") not in INCLUDED_FORKS:
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in excluded:
                continue
            lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]
            lang_colors[name] = edge["node"].get("color") or "#8b949e"

    raw_top = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:5]
    raw_total = sum(v for _, v in raw_top) or 1
    top_langs = [(k, v) for k, v in raw_top if (v / raw_total * 100) >= 0.5] or raw_top[:1]
    total_lang_bytes = sum(v for _, v in top_langs) or 1

    width = 775
    cell = 11
    gap = 3
    step = cell + gap
    left_pad = 18
    top_pad = 56
    palette = ["#161b22", "#0c2d6b", "#1158c7", "#388bfd", "#79c0ff"]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    month_svg: list[str] = []
    seen_months: set[tuple[int, int]] = set()
    for col, week in enumerate(weeks):
        for day in week["contributionDays"]:
            dt = date.fromisoformat(day["date"])
            key = (dt.year, dt.month)
            if dt.day <= 7 and key not in seen_months:
                seen_months.add(key)
                x = left_pad + col * step
                if x <= width - 34:
                    month_svg.append(
                        f'<text x="{x}" y="{top_pad - 8}" fill="#8b949e" font-size="10" '
                        f'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">'
                        f'{months[dt.month - 1]}</text>'
                    )
                break

    cells_svg: list[str] = []
    for col, week in enumerate(weeks):
        for row, day in enumerate(week["contributionDays"]):
            cnt = day["contributionCount"]
            lvl = level_for(cnt, non_zero)
            x = left_pad + col * step
            y = top_pad + row * step
            title = f"{day['date']}: {cnt} contribution{'s' if cnt != 1 else ''}"
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" '
                f'fill="{palette[lvl]}" stroke="#ffffff" stroke-opacity="0.05" stroke-width="0.5">'
                f"<title>{escape(title)}</title></rect>"
            )

    bar_y = top_pad + 7 * step + 10
    bar_w = width - left_pad * 2
    bar_svg: list[str] = [
        f'<clipPath id="lang-bar-clip"><rect x="{left_pad}" y="{bar_y}" width="{bar_w}" height="6" rx="3"/></clipPath>',
        '<g clip-path="url(#lang-bar-clip)">',
    ]
    cursor_x = float(left_pad)
    for name, size in top_langs:
        seg_w = bar_w * (size / total_lang_bytes)
        color = lang_colors.get(name, "#8b949e")
        bar_svg.append(
            f'<rect x="{cursor_x:.2f}" y="{bar_y}" width="{max(seg_w, 2.0):.2f}" height="6" fill="{color}"/>'
        )
        cursor_x += seg_w
    bar_svg.append("</g>")

    legend_y = bar_y + 22
    lang_items: list[str] = []
    lx = left_pad
    for name, size in top_langs:
        pct = size / total_lang_bytes * 100
        color = lang_colors.get(name, "#8b949e")
        label = f"{name} {pct:.1f}%"
        lang_items.append(
            f'<circle cx="{lx + 4}" cy="{legend_y - 3.5}" r="3.5" fill="{color}"/>'
            f'<text x="{lx + 11}" y="{legend_y}" fill="#c9d1d9" font-size="10" '
            f'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{escape(label)}</text>'
        )
        lx += int(len(label) * 6.0) + 22

    legend_right = width - left_pad
    scale_svg = [
        f'<text x="{legend_right - 108}" y="{legend_y}" fill="#8b949e" font-size="10" '
        f'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Less</text>'
    ]
    for idx, color in enumerate(palette):
        sx = legend_right - 82 + idx * 12
        scale_svg.append(
            f'<rect x="{sx}" y="{legend_y - 8}" width="9" height="9" rx="2" fill="{color}"/>'
        )
    scale_svg.append(
        f'<text x="{legend_right - 20}" y="{legend_y}" fill="#8b949e" font-size="10" '
        f'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">More</text>'
    )

    height = legend_y + 14
    headline = f"{total_contribs} contributions (12m) · {active_days} active days · {current_streak}d streak"

    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub Activity">',
            f'  <rect width="{width}" height="{height}" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1"/>',
            f'  <text x="{left_pad}" y="24" fill="#f0f6fc" font-size="13" font-weight="600" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">GitHub Commit Activity · @{escape(USERNAME)}</text>',
            f'  <text x="{width - left_pad}" y="24" text-anchor="end" fill="#58a6ff" font-size="11.5" font-weight="600" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">{escape(headline)}</text>',
            "  " + "\n  ".join(month_svg),
            "  " + "\n  ".join(cells_svg),
            "  " + "\n  ".join(bar_svg),
            "  " + "\n  ".join(lang_items),
            "  " + "\n  ".join(scale_svg),
            "</svg>",
            "",
        ]
    )


def main() -> int:
    user_data = fetch_graphql()
    ai_summary = fetch_ai_summary()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ACTIVITY_OUT.write_text(render_activity_svg(user_data), encoding="utf-8")
    KPI_OUT.write_text(render_kpi_svg(user_data, ai_summary), encoding="utf-8")
    print(f"Wrote {ACTIVITY_OUT} and {KPI_OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
