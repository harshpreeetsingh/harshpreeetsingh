<img width="100%" src="assets/hero.svg" alt="Harshpreet Singh · Applied AI and backend engineering">

<p align="center"><a href="https://harshpreeetsingh.github.io/Fieldwork/portfolio.html">Portfolio</a> · <a href="https://harshpreeetsingh.github.io/Fieldwork/Harshpreet-Singh-Resume.pdf">Resume</a></p>

<p align="center"><a href="https://instagram.com/haxrshz"><img src="assets/instagram.png" alt="Instagram" width="40" height="40"></a> &nbsp; <a href="https://www.linkedin.com/in/harshpreeetsingh"><img src="assets/linkedin.webp" alt="LinkedIn" width="40" height="40"></a> &nbsp; <a href="https://x.com/haxrshz"><img src="assets/x.webp" alt="X" width="40" height="40"></a> &nbsp; <a href="mailto:harshs7879@gmail.com"><img src="assets/gmail.webp" alt="Gmail" width="40" height="40"></a></p>

I build AI evaluation tools and automate release checks. I built [ThreadBrief](https://github.com/harshpreeetsingh/ThreadBrief) with n8n to sort GitHub notifications into review requests, mentions and CI alerts. I’m based in Punjab, India, and study computer science at Thapar Institute of Engineering and Technology (B.E. 2026).

## AI engineering and automation

<img src="assets/n8n.svg" width="92" alt="n8n"> <img src="assets/githubactions.svg" width="92" alt="Actions"> <img src="assets/ollama.svg" width="92" alt="Ollama"> <img src="assets/qwen.svg" width="92" alt="Qwen 2.5"> <img src="assets/huggingface.svg" width="92" alt="Transformers.js"> <img src="assets/onnx.svg" width="92" alt="ONNX"> <img src="assets/baai.svg" width="92" alt="BGE Small"> <img src="assets/cloudflare.svg" width="92" alt="Workers AI">

- **Automated evaluation** — [GitHub Actions](https://github.com/harshpreeetsingh/ReplayGate/blob/main/.github/workflows/check.yml) tests ReplayGate’s release rule on pushes and pull requests. ReplayGate flags a regression when a previously correct answer becomes a miss, even if overall accuracy improves. [Regression test](https://github.com/harshpreeetsingh/ReplayGate/blob/main/test_demo.py)
- **Embedding models** — MetricDesk matches words like “town” to CSV columns like “city” using [MiniLM in the browser](https://github.com/harshpreeetsingh/MetricDesk/blob/main/docs/inference.js) or [BGE Small on Cloudflare Workers AI](https://github.com/harshpreeetsingh/MetricDesk/blob/main/edge/worker.js).
- **Structured outputs** — In MetricDesk’s Python API, I use Ollama with Qwen 2.5 to propose a query plan. The API validates the plan and builds the SQL for SQLite. [Query validation](https://github.com/harshpreeetsingh/MetricDesk/blob/main/main.py#L161-L216)

## Selected projects

**[GitStore](https://github.com/harshpreeetsingh/Git-Store)** · [Browse apps ↗](https://harshpreeetsingh.github.io/Git-Store/app/)

Find open-source apps and install them through WinGet, Homebrew or Flatpak.

**[ReplayGate](https://github.com/harshpreeetsingh/ReplayGate)** · [See results ↗](https://github.com/harshpreeetsingh/ReplayGate/blob/main/comparison.json)

Catch regressions when prompts change. In a 30-query banking test, the larger model got seven more answers right, but p95 latency rose from 90 to 574 ms.

**[MetricDesk](https://github.com/harshpreeetsingh/MetricDesk)** · [View benchmark ↗](https://github.com/harshpreeetsingh/MetricDesk/blob/main/benchmark.py)

Ask a question about a CSV and inspect the calculation. The app checks the model’s query plan before SQLite runs it.

### More projects

- [Fieldwork](https://github.com/harshpreeetsingh/Fieldwork) — Practice six debugging interviews in your browser.
- [RowWitness](https://github.com/harshpreeetsingh/RowWitness) — Check CSV migrations without printing sensitive row values.
- [PRTC Alert](https://github.com/harshpreeetsingh/PRTC-Alert) — Get alerts about bus disruptions in Punjab.

## Merged contributions

- **[Flask-Babel #254](https://github.com/python-babel/flask-babel/pull/254)** — Fixed formatting of lazy translations and tested the same object in English and German request contexts.
- **Verity** — [Preserved pasted text](https://github.com/Wareeday/Verity-LLM-Verification/pull/24) when users exceeded a limit and [stopped blank questions](https://github.com/Wareeday/Verity-LLM-Verification/pull/25) before model generation.

## Core stack

<img src="assets/python.svg" width="92" alt="Python"> <img src="assets/fastapi.svg" width="92" alt="FastAPI"> <img src="assets/sqlite.svg" width="92" alt="SQLite"> <img src="assets/mysql.svg" width="92" alt="MySQL"> <img src="assets/typescript.svg" width="92" alt="TypeScript"> <img src="assets/react.svg" width="92" alt="React"> <img src="assets/docker.svg" width="92" alt="Docker"> <img src="assets/githubactions.svg" width="92" alt="Actions">

## Coursework and other tools

### Languages and web

<img src="assets/c.svg" width="92" alt="C"> <img src="assets/cplusplus.svg" width="92" alt="C++"> <img src="assets/java.svg" width="92" alt="Java"> <img src="assets/javascript.svg" width="92" alt="JavaScript"> <img src="assets/html5.svg" width="92" alt="HTML5"> <img src="assets/css3.svg" width="92" alt="CSS"> <img src="assets/sass.svg" width="92" alt="Sass"> <img src="assets/tailwindcss.svg" width="92" alt="Tailwind"> <img src="assets/bootstrap.svg" width="92" alt="Bootstrap"> <img src="assets/nodejs.svg" width="92" alt="Node.js"> <img src="assets/express.svg" width="92" alt="Express"> <img src="assets/nextjs.svg" width="92" alt="Next.js"> <img src="assets/redux.svg" width="92" alt="Redux"> <img src="assets/wordpress.svg" width="92" alt="WordPress"> <img src="assets/electron.svg" width="92" alt="Electron"> <img src="assets/android.svg" width="92" alt="Android">

### Data and machine learning

<img src="assets/numpy.svg" width="92" alt="NumPy"> <img src="assets/pandas.svg" width="92" alt="Pandas"> <img src="assets/matplotlib.svg" width="92" alt="Matplotlib"> <img src="assets/scikitlearn.svg" width="92" alt="scikit-learn"> <img src="assets/tensorflow.svg" width="92" alt="TensorFlow"> <img src="assets/matlab.svg" width="92" alt="MATLAB"> <img src="assets/postgresql.svg" width="92" alt="PostgreSQL"> <img src="assets/mongodb.svg" width="92" alt="MongoDB"> <img src="assets/oracle.svg" width="92" alt="Oracle"> <img src="assets/firebase.svg" width="92" alt="Firebase">

### Systems and development

<img src="assets/linux.svg" width="92" alt="Linux"> <img src="assets/bash.svg" width="92" alt="Bash"> <img src="assets/git.svg" width="92" alt="Git"> <img src="assets/github.svg" width="92" alt="GitHub"> <img src="assets/gitlab.svg" width="92" alt="GitLab"> <img src="assets/postman.svg" width="92" alt="Postman"> <img src="assets/amazonwebservices.svg" width="92" alt="AWS"> <img src="assets/googlecloud.svg" width="92" alt="GCP"> <img src="assets/arduino.svg" width="92" alt="Arduino"> <img src="assets/androidstudio.svg" width="92" alt="Android Studio">

### Design and media

<img src="assets/figma.svg" width="92" alt="Figma"> <img src="assets/canva.svg" width="92" alt="Canva"> <img src="assets/aftereffects.svg" width="92" alt="After Effects"> <img src="assets/premierepro.svg" width="92" alt="Premiere Pro">

## GitHub activity

<img width="100%" src="assets/activity.svg" alt="256 contributions, 15 active days, 108 stars and 31 followers">

<sub>Contributions and active days for 2026 through 29 Dec · [Devicon](https://github.com/devicons/devicon) · [Lobe Icons](https://github.com/lobehub/lobe-icons) · [Simple Icons](https://simpleicons.org/)</sub>

![Profile views](https://komarev.com/ghpvc/?username=harshpreeetsingh&label=Profile%20views&color=1f6feb&style=flat)
