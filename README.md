<div align="center">

<img src="./assets/hero.svg?v=lab4" alt="Vamsi Krishna Dasari — AI engineer, LLM systems and data. A schematic shows data flowing through retrieve, generate and evaluate, past a release gate, to ship." width="100%" />

</div>

<div align="center">
  <a href="https://dasarivamsikrishna07.github.io/"><img src="./assets/btn-portfolio.svg?v=lab4" alt="Portfolio: dasarivamsikrishna07.github.io" height="56" /></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/vamsikrishna-dasari/"><img src="./assets/btn-linkedin.svg?v=lab4" alt="LinkedIn: in/vamsikrishna-dasari" height="56" /></a>
  &nbsp;
  <a href="mailto:dasarivamsikrishna07@gmail.com"><img src="./assets/btn-email.svg?v=lab4" alt="Email: dasarivamsikrishna07@gmail.com" height="56" /></a>
</div>

<br />

<img src="./assets/div-about.svg?v=lab4" alt="01 — About" width="100%" />

### Hi, I'm Vamsi.

I build AI systems, and I don't call one finished until a number says it works and a gate stops it when it doesn't.

- **By day:** GenAI engineer building LLM agents, RAG and evaluation for enterprise SAP integration.
- **On the side:** a transformer built from scratch in Rust, code search evaluated on real GitHub issues, and evaluation tooling.
- **Portfolio:** [dasarivamsikrishna07.github.io](https://dasarivamsikrishna07.github.io/): my projects, experience and resume in one place, set in a snowy mountain valley rendered live in the browser.
- **What I care about:** measurable AI, deterministic cores, software that runs offline and keeps data on your machine.

<img src="./assets/div-work.svg?v=lab4" alt="02 — Selected work" width="100%" />

<a href="https://github.com/dasarivamsikrishna07/ferrite">
  <img src="./assets/sheet-ferrite.svg?v=lab5" alt="Sheet 02 — Ferrite: 45 of 45 operations match PyTorch, 38 tests passing, no ML libraries used." width="100%" />
</a>

**[Ferrite](https://github.com/dasarivamsikrishna07/ferrite)**: a GPT transformer, its reverse-mode autograd engine and an exact GPT-2 BPE tokenizer, written from scratch in Rust. Every backward pass is derived by hand and verified against PyTorch golden files, whole-model gradients included, and the reference is itself cross-checked against Hugging Face GPT-2. Training resumes bit-identically after a crash. Next: a CUDA backend and **Ember**, a ~100M-parameter model trained on free GPUs.
<sub>`Rust` · `rayon` · `autograd` · `GPT-2` · `BPE` · `PyTorch (reference only)` · `GitHub Actions`</sub>

<br /><br />

<a href="https://github.com/dasarivamsikrishna07/reposcope">
  <img src="./assets/sheet-reposcope.svg?v=lab5" alt="Sheet 03 — RepoScope: evaluated on 140 SWE-bench Lite issues, 3 retrievers, re-indexing 42 times faster than a full index. In progress." width="100%" />
</a>

**[RepoScope](https://github.com/dasarivamsikrishna07/reposcope)** *(in progress)*: given a bug report, find the files and functions that need to change. A content-addressed code index (tree-sitter symbols plus import, call and inherit edges) in Postgres + pgvector, keyword, embedding and hybrid retrieval, and an eval harness on real SWE-bench Lite issues that publishes every result, weak baselines included, with the analysis of why.
<sub>`Python` · `tree-sitter` · `PostgreSQL` · `pgvector` · `ONNX Runtime` · `SWE-bench` · `mypy --strict`</sub>

<br /><br />

<a href="https://github.com/dasarivamsikrishna07/ragops-lab">
  <img src="./assets/sheet-ragops.svg?v=lab5" alt="Sheet 04 — RAGOps Lab: 28 labelled eval cases, 3 configs, 1 release gate in CI." width="100%" />
</a>

**[RAGOps Lab](https://github.com/dasarivamsikrishna07/ragops-lab)**: a teaching project on Evaluation & LLMOps, told in five acts: *failure → investigation → improvement → regression → challenge*. A 28-case labelled dataset separates retrieval errors from generation errors, hybrid retrieval plus a grounded prompt fixes them, and a real GitHub Actions release gate blocks a cost-cutting regression.
<sub>`Python` · `RAG` · `Gemini` · `Streamlit` · `pytest` · `GitHub Actions`</sub>

<br /><br />

<a href="https://github.com/dasarivamsikrishna07/import-doctor">
  <img src="./assets/sheet-import-doctor.svg?v=lab5" alt="Sheet 05 — Import Doctor: 342 tests passing, 98% coverage, 4 file formats." width="100%" />
</a>

**[Import Doctor](https://github.com/dasarivamsikrishna07/import-doctor)**: an offline data-quality engine for CSV, Excel, JSON and XML. It reports each issue in plain language and repairs it reversibly. The validation core is fully deterministic, and its architecture rules are enforced in CI.
<sub>`Python 3.12` · `mypy --strict` · `ruff` · `import-linter` · `pytest`</sub>

<br /><br />

**[Ask Vamsi](https://deploy-agent-chi.vercel.app)**: a public AI agent, live on Vercel, that answers recruiters' questions about my work. It answers only from a reviewed profile through three read-only tools, has no shell, file or web access, and enforces per-visitor rate limits and per-session token caps. [Code](https://github.com/dasarivamsikrishna07/deploy-agent).
<sub>`TypeScript` · `eve` · `Next.js` · `Gemini` · `Vercel`</sub>

<br /><br />

<img src="./assets/sheet-skillup.svg?v=lab5" alt="Sheet 06 — SkillUp Arena: 639 DSA problems, 245 GATE pages, 3,088 practice questions. Private repository." width="100%" />

**SkillUp Arena** *(private)*: a static, offline-first study library generated by a single dependency-free Python script. It holds 962 lesson pages across 41 topics: DSA with runnable, tested solutions; GATE CS and Data Science & AI with worked numericals; and system design.
<sub>`Python` · `HTML` · `static site generation`</sub>

<img src="./assets/div-builds.svg?v=lab4" alt="03 — Smaller builds" width="100%" />

| | Project | What it is | Built with |
|:-:|---|---|---|
| ◆ | **[Neon Blocks](https://github.com/dasarivamsikrishna07/Block-Puzzle-Game)** | Falling-block puzzle with neon glow, particles, power-ups and mobile controls. **[▶ Play in the browser](https://dasarivamsikrishna07.github.io/Block-Puzzle-Game/)** | `Pygame` `WebAssembly` |
| ◆ | **[ResumeForge](https://github.com/dasarivamsikrishna07/ResumeForge)** | Resume builder, ATS checker, mock interviews and aptitude practice for students. **[▶ Open](https://dasarivamsikrishna07.github.io/ResumeForge/)** | `JavaScript` `Node.js` |
| ◆ | **[Age & Gender Prediction](https://github.com/dasarivamsikrishna07/age-gender-prediction)** | Real-time face detection with age and gender prediction from a webcam or an uploaded image. | `Flask` `OpenCV DNN` |
| ▤ | **[Amazon Sales Analysis](https://github.com/dasarivamsikrishna07/Amazon_Sales_Analysis)** | Pricing, discount and rating patterns, from cleaning through EDA to dashboards. | `pandas` `SQL` `Power BI` |
| ▤ | **[Bank Loan Dashboard](https://github.com/dasarivamsikrishna07/bank-loan-dashboard)** | Approval, default-risk and demographic analysis of a loan book. | `Power BI` |
| ▤ | **[Car Sales Insights](https://github.com/dasarivamsikrishna07/Car_Sales_Analysis)** | Regional, model and customer-segment trends with drill-through. | `Power BI` `Excel` |

<img src="./assets/div-bom.svg?v=lab4" alt="04 — Bill of materials" width="100%" />

| Part | Specification |
|---|---|
| **GenAI** | Agentic & multi-agent systems · RAG · hybrid search · reranking · tool calling · MCP · knowledge graphs · LLM evaluation |
| **Frameworks** | LangGraph · LangChain · FastAPI · Flask · Pydantic · Streamlit · Next.js |
| **Languages** | Python · Rust · TypeScript · SQL |
| **Data** | PostgreSQL (pgvector) · Neo4j · Supabase · pandas · NumPy · OpenCV · Power BI |
| **Quality** | pytest · mypy (strict) · ruff · import-linter · Langfuse |
| **Ship** | Docker · GitHub Actions · SAP BTP (Cloud Foundry) · Google Cloud Run · Vercel |

<img src="./assets/div-log.svg?v=lab4" alt="05 — Field log" width="100%" />

<img src="./assets/field-log.svg?v=lab4" alt="Field log: contribution grid for the last 12 months with current streak, longest streak, total contributions and language mix. Re-plotted daily from the GitHub API." width="100%" />

<div align="center"><sub>Re-plotted every morning by <a href="./.github/workflows/field-log.yml">a GitHub Action</a> from the GitHub API. No third-party stats services.</sub></div>

<br />

<img src="./assets/div-lab.svg?v=lab4" alt="06 — Creative lab" width="100%" />

<details>
<summary><b>Open the creative lab</b>: generative art and small things made for people</summary>


Small things made for fun and for people. Click a picture to open it live.

<table>
<tr>
<td colspan="2">
<a href="https://dasarivamsikrishna07.github.io/everbloom/"><img src="./assets/lab/everbloom.jpg?v=lab3" alt="Everbloom preview: a 3D flower meadow with beds of roses, tulips and lavender either side of a mown path leading to a rose arch, with mountains behind" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/everbloom">Everbloom</a></b> · <a href="https://dasarivamsikrishna07.github.io/everbloom/">▶ Open</a>
<br /><sub>A 3D garden you plant yourself. Fifteen species of flower bloom from real photographs on living stems, sway in the wind and follow the sun, the weather and the stars through a full day and night. You can share a garden as a link or record it as a video, all in your browser.</sub>
<br /><sub><code>React</code> <code>Three.js</code> <code>GLSL</code> <code>react-three-fiber</code> <code>Zustand</code> <code>Vite</code></sub>
</td>
</tr>
<tr>
<td colspan="2">
<a href="https://dasarivamsikrishna07.github.io/python_portrait/"><img src="./assets/lab/oil-painting-studio.jpg?v=lab3" alt="Oil Painting Studio preview: a mountain lake at sunrise repainted as an oil painting in thick, curved brushstrokes" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/python_portrait">Oil Painting Studio</a></b> · <a href="https://dasarivamsikrishna07.github.io/python_portrait/">▶ Open</a>
<br /><sub>Drop in any photo and watch it painted in oil, stroke by stroke, from the first block-in to the last highlight. It follows Hertzmann's curved-brushstroke method, gives faces a portrait painter's treatment, and runs entirely in your browser, so your photo is never uploaded.</sub>
<br /><sub><code>JavaScript</code> <code>Canvas</code> <code>MediaPipe</code> <code>Python</code> <code>OpenCV</code></sub>
</td>
</tr>
<tr>
<td colspan="2">
<a href="https://dasarivamsikrishna07.github.io/a-thousand-ways/"><img src="./assets/lab/a-thousand-ways.jpg?v=lab4" alt="A Thousand Ways preview: a glowing heart drawn from I love you in 206 languages" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/a-thousand-ways">A Thousand Ways to Say I Love You</a></b> · <a href="https://dasarivamsikrishna07.github.io/a-thousand-ways/">▶ Open</a>
<br /><sub>A short animated story that ends in a heart drawn from "I love you" in 206 languages, with a star hiding a note. Open the language list to browse every one.</sub>
<br /><sub><code>Next.js</code> <code>TypeScript</code> <code>Canvas</code> <code>Wiktionary data</code> <code>Playwright</code></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://dasarivamsikrishna07.github.io/sunflower/"><img src="./assets/lab/sunflower.jpg?v=lab4" alt="Sunflowers preview" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/sunflower">Sunflowers</a></b> · <a href="https://dasarivamsikrishna07.github.io/sunflower/">▶ Open</a>
<br /><sub>Hand-drawn sunflowers that grow, sway and bloom on a night canvas.</sub>
<br /><sub><code>HTML</code> <code>CSS</code> <code>JS</code></sub>
</td>
<td width="50%" valign="top">
<a href="https://dasarivamsikrishna07.github.io/birthday_wish/"><img src="./assets/lab/birthday-wish.jpg?v=lab4" alt="Birthday Card preview" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/birthday_wish">Birthday Card</a></b> · <a href="https://dasarivamsikrishna07.github.io/birthday_wish/">▶ Open</a>
<br /><sub>A six-page birthday card: surprise intro, memory lane, awards and a letter.</sub>
<br /><sub><code>HTML</code> <code>CSS</code> <code>JS</code></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://dasarivamsikrishna07.github.io/be-my-valentine/"><img src="./assets/lab/be-my-valentine.jpg?v=lab4" alt="Be My Valentine preview" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/be-my-valentine">Be My Valentine</a></b> · <a href="https://dasarivamsikrishna07.github.io/be-my-valentine/">▶ Open</a>
<br /><sub>The No button runs away. Add <code>?to=Name</code> to the link to personalise it.</sub>
<br /><sub><code>HTML</code> <code>CSS</code> <code>JS</code></sub>
</td>
<td width="50%" valign="top">
<a href="https://dasarivamsikrishna07.github.io/flower2_python/"><img src="./assets/lab/sakura.jpg?v=lab4" alt="Sakura in 3D preview" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/flower2_python">Sakura in 3D</a></b> · <a href="https://dasarivamsikrishna07.github.io/flower2_python/">▶ Open</a>
<br /><sub>A cherry branch grows and blooms, petals and all. Every frame is computed by one Python script, no 3D engine.</sub>
<br /><sub><code>Python</code> <code>NumPy</code> <code>OpenCV</code></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://dasarivamsikrishna07.github.io/lily-animation-python/"><img src="./assets/lab/lily.jpg?v=lab4" alt="Lily bouquet preview" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/lily-animation-python">Lily bouquet</a></b> · <a href="https://dasarivamsikrishna07.github.io/lily-animation-python/">▶ Open</a>
<br /><sub>Oriental lilies open petal by petal in 3D, rendered procedurally frame by frame.</sub>
<br /><sub><code>Python</code> <code>NumPy</code> <code>OpenCV</code></sub>
</td>
<td width="50%" valign="top">
<a href="https://dasarivamsikrishna07.github.io/eye_python/"><img src="./assets/lab/eye.jpg?v=lab4" alt="The Eye Within Words preview" width="100%" /></a>
<br /><b><a href="https://github.com/dasarivamsikrishna07/eye_python">The Eye Within Words</a></b> · <a href="https://dasarivamsikrishna07.github.io/eye_python/">▶ Open</a>
<br /><sub>Thousands of quotes arrange themselves into an eye that blinks and follows your cursor.</sub>
<br /><sub><code>Python</code> <code>Canvas</code> <code>JS</code></sub>
</td>
</tr>
</table>


</details>

<img src="./assets/revisions.svg?v=lab4" alt="Revision history — A: data analytics. B: computer vision. C: LLM systems, the current revision." width="100%" />

<div align="center">
  <a href="https://dasarivamsikrishna07.github.io/"><img src="./assets/btn-portfolio.svg?v=lab4" alt="Portfolio: dasarivamsikrishna07.github.io" height="56" /></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/vamsikrishna-dasari/"><img src="./assets/btn-linkedin.svg?v=lab4" alt="LinkedIn: in/vamsikrishna-dasari" height="56" /></a>
  &nbsp;
  <a href="mailto:dasarivamsikrishna07@gmail.com"><img src="./assets/btn-email.svg?v=lab4" alt="Email: dasarivamsikrishna07@gmail.com" height="56" /></a>
</div>

<div align="center">
<sub>Every drawing on this sheet is hand-built SVG, generated by <a href="./tools/build.py"><code>tools/build.py</code></a>. No templates, no third-party widgets.</sub>
</div>
