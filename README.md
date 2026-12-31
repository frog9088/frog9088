<p align="center">
  <img src="./assets/header.svg" alt="Jungmin Lee — AI Safety Researcher & ML Systems Engineer" width="100%"/>
</p>

<p align="center">
  <a href="https://jungmin-lee-lab.starjungmin.chatgpt.site/"><strong>Portfolio</strong></a> &nbsp; · &nbsp;
  <a href="https://open-texture-a40.notion.site/Jungmin-Lee-4370fd754bed81fd9691c0709126ce13"><strong>Notion</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/%EC%A0%95%EB%AF%BC-%EC%9D%B4-1bbb55310/"><strong>LinkedIn</strong></a> &nbsp; · &nbsp;
  <a href="https://jungmin-lee-lab.starjungmin.chatgpt.site/research.html"><strong>Research</strong></a> &nbsp; · &nbsp;
  <a href="https://jungmin-lee-lab.starjungmin.chatgpt.site/coursework.html#catalog"><strong>University projects</strong></a>
</p>

### Activity

<p align="center">
  <img src="./assets/kpi-strip.svg" alt="Key Metrics" width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/frog9088/ai-usage-grass">
    <img src="https://raw.githubusercontent.com/frog9088/ai-usage-grass/main/ai-usage-grass.svg" alt="AI Token Grass" width="100%"/>
  </a>
</p>

<p align="center">
  <img src="./assets/github-activity.svg" alt="GitHub Commit Activity" width="100%"/>
</p>

<sub>Daily AI usage by provider via <a href="https://github.com/frog9088/orbitbar">OrbitBar</a> · GitHub contributions and language mix over the last 12 months. [How the heatmap works](https://github.com/frog9088/ai-usage-grass)</sub>

---

I study what neural networks retain after unlearning and how image classifiers respond to perturbations. I also build retrieval systems that trace answers back to a page in a report or a file in a codebase.

## Selected research

**[Machine unlearning without class labels](https://doi.org/10.1016/j.knosys.2026.116283)** · Knowledge-Based Systems, 2026 · Co-first author

We separated features specific to the data being removed from features shared with the retained data. We evaluated both forgetting and retention across four deletion settings. [Experiments and figures](https://jungmin-lee-lab.starjungmin.chatgpt.site/research.html#r0) · [BibTeX](https://jungmin-lee-lab.starjungmin.chatgpt.site/publication.bib)

**Adversarial robustness** · Two first-author conference papers

- [CGR-MART · IEIE 2026](https://jungmin-lee-lab.starjungmin.chatgpt.site/research.html#conf2) — I used the change in confidence under perturbation to reweight training examples. On CIFAR-10 with ResNet-18, accuracy under a 20-step attack reached **56.32%**, 1.62 percentage points above MART. Clean accuracy changed from 82.72% to 82.75%.
- [RiFT · ASK 2025](https://jungmin-lee-lab.starjungmin.chatgpt.site/research.html#conf3) — I included BatchNorm layers in selective fine-tuning to study the trade-off between clean accuracy and robustness. [Separate course experiment on tuning two layers](https://jungmin-lee-lab.starjungmin.chatgpt.site/study-rift.html)

**[Why CLIP predictions can flip after correction](https://jungmin-lee-lab.starjungmin.chatgpt.site/research.html#r1)** · Master's thesis research

I studied how unequal text residual lengths can push an incorrect class ahead even when the image representation moves in the intended direction. I proposed a global–local readout (GLD) to reduce that effect.

## AI systems · from code to results

### [Financial document QA](https://github.com/frog9088/Samsung_OCR-Chatbot) · Samsung Securities program, Grand Prize

I worked on table detection, OCR and retrieval in a six-person team. We separated tables from body text and combined embedding search with BM25. In the final demo, the system returned Qualcomm's quarterly revenue with a page reference that matched the report.

[Table detection and masking](https://github.com/frog9088/Samsung_OCR-Chatbot/blob/main/llm_rag.py#L286-L329) · [Hybrid retrieval](https://github.com/frog9088/Samsung_OCR-Chatbot/blob/main/llm_rag.py#L139-L170) · [Early answers vs. final demo](https://jungmin-lee-lab.starjungmin.chatgpt.site/study-samsung.html) · [Personal repository](https://github.com/frog9088/samsung_ocr_chatbot)

### [DoDoDocs](https://github.com/DoDoDocs/dododocs-ai) · Kakao Tech Bootcamp, AI engineering

I built the code analysis, documentation and QA components. Our test run on one Java Spring repository produced **75 Markdown files** — 9 controller guides, 64 test documents and 2 summaries. The chatbot searches source code and generated documentation separately so a reader can check an answer against the implementation.

[Document processor](https://github.com/DoDoDocs/dododocs-ai/blob/develop/ktb_document_processor.py) · [Dual-index retrieval](https://github.com/DoDoDocs/dododocs-ai/blob/chat_server/ktb_chatbot.py#L85-L105) · [Generated example](https://github.com/frog9088/markdown_testing/blob/main/dododocs/42kko/dododocs/RestController/AuthController.md) · [Follow-up questions and verification](https://jungmin-lee-lab.starjungmin.chatgpt.site/study-docs.html)

## University projects

| Project | What I implemented or tested |
| --- | --- |
| [Parfumo · recommendation code](https://github.com/AromaAlchemists/parfumo/blob/deploy/backend/recsys.py#L23-L90) | Ranked candidates by season and use, then searched reviews for the user's description. [Example recommendations](https://jungmin-lee-lab.starjungmin.chatgpt.site/study-parfumo.html) |
| [Student outcomes · code](https://github.com/frog9088/DM24_FinalProject) | Combined four models using cross-validation to predict graduation, continued enrollment or dropout. |
| [Pintos · C](https://github.com/frog9088/OS) | Implemented system calls, process synchronization and scheduling. [Scheduler test results](https://jungmin-lee-lab.starjungmin.chatgpt.site/coursework.html#pintos) |
| [Named entity recognition · error analysis](https://jungmin-lee-lab.starjungmin.chatgpt.site/study-ner.html) | Compared LSTM and BiLSTM predictions. Organization tokens misclassified as locations fell from 170 to 69 on the validation set. |
| [Memory allocator · benchmark](https://jungmin-lee-lab.starjungmin.chatgpt.site/study-allocator.html) | Implemented 20 segregated free lists and coalescing in C. All 11 traces passed validation, with 73% memory utilization. |

[20 case studies](https://jungmin-lee-lab.starjungmin.chatgpt.site/coursework.html#cases) · [Browse all 54 projects and assignments](https://jungmin-lee-lab.starjungmin.chatgpt.site/coursework.html#catalog) · [Bootcamp notebooks](https://github.com/frog9088/kakaotech_bootcamp_AI)

<details>
<summary><strong>More engineering projects</strong> · developer tools, computer vision and web apps</summary>

- [OrbitBar](https://github.com/frog9088/orbitbar) — Integrated multi-provider AI usage tracking, window tiling and menu bar controls in a macOS app. It syncs daily token totals to AI Token Grass.
- [AI Token Grass](https://github.com/frog9088/ai-usage-grass) — Renders daily provider totals as an SVG heatmap without storing prompts or file paths.
- [Fisheye table occupancy](https://jungmin-lee-lab.starjungmin.chatgpt.site/projects.html#p0) — Combined four dewarped views, RF-DETR detection and temporal tracking to distinguish seated visitors from passersby.
- [Heart-Harmony](https://jungmin-lee-lab.starjungmin.chatgpt.site/projects.html#p4) — Built a FastAPI translation backend that uses conversation history to preserve tone in cross-language chat.
- **Market briefing and screening** — Automated end-of-day screening and PDF generation with Python, Pandas and headless Chromium.
- [Browser games and personal projects](https://jungmin-lee-lab.starjungmin.chatgpt.site/studio.html) — Built a pixel-art platformer and a rhythm game with JavaScript, Canvas and Web Audio.

</details>

<details>
<summary><strong>Tools and languages</strong></summary>

<table>
  <tr>
    <th align="left" width="33%">ML &amp; Research</th>
    <th align="left" width="33%">Systems &amp; Engineering</th>
    <th align="left" width="34%">Data &amp; Visualization</th>
  </tr>
  <tr>
    <td valign="top">
      <img src="https://img.shields.io/badge/Python-161b22?style=flat-square&logo=python&logoColor=3776AB" alt="Python"/>
      <img src="https://img.shields.io/badge/PyTorch-161b22?style=flat-square&logo=pytorch&logoColor=EE4C2C" alt="PyTorch"/>
      <img src="https://img.shields.io/badge/Hugging_Face-161b22?style=flat-square&logo=huggingface&logoColor=FFD21E" alt="Hugging Face"/>
      <img src="https://img.shields.io/badge/FAISS-161b22?style=flat-square&logo=meta&logoColor=0467DF" alt="FAISS"/>
      <img src="https://img.shields.io/badge/scikit--learn-161b22?style=flat-square&logo=scikitlearn&logoColor=F7931E" alt="scikit-learn"/>
      <img src="https://img.shields.io/badge/CUDA-161b22?style=flat-square&logo=nvidia&logoColor=76B900" alt="CUDA"/>
    </td>
    <td valign="top">
      <img src="https://img.shields.io/badge/Swift-161b22?style=flat-square&logo=swift&logoColor=F05138" alt="Swift"/>
      <img src="https://img.shields.io/badge/FastAPI-161b22?style=flat-square&logo=fastapi&logoColor=009688" alt="FastAPI"/>
      <img src="https://img.shields.io/badge/Docker-161b22?style=flat-square&logo=docker&logoColor=2496ED" alt="Docker"/>
      <img src="https://img.shields.io/badge/Linux-161b22?style=flat-square&logo=linux&logoColor=FCC624" alt="Linux"/>
      <img src="https://img.shields.io/badge/Git-161b22?style=flat-square&logo=git&logoColor=F05032" alt="Git"/>
      <img src="https://img.shields.io/badge/JavaScript-161b22?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript"/>
    </td>
    <td valign="top">
      <img src="https://img.shields.io/badge/Pandas-161b22?style=flat-square&logo=pandas&logoColor=150458" alt="Pandas"/>
      <img src="https://img.shields.io/badge/NumPy-161b22?style=flat-square&logo=numpy&logoColor=4DABCF" alt="NumPy"/>
      <img src="https://img.shields.io/badge/SQLite-161b22?style=flat-square&logo=sqlite&logoColor=003B57" alt="SQLite"/>
      <img src="https://img.shields.io/badge/OpenCV-161b22?style=flat-square&logo=opencv&logoColor=5C3EE8" alt="OpenCV"/>
      <img src="https://img.shields.io/badge/D3.js-161b22?style=flat-square&logo=d3dotjs&logoColor=F9A03C" alt="D3.js"/>
    </td>
  </tr>
</table>

</details>
