<img width="100%" src="assets/hero.svg" alt="Harshpreet Singh · Applied AI and backend engineering">

<p align="center"><a href="https://harshpreeetsingh.github.io/Fieldwork/portfolio.html">Portfolio</a> · <a href="https://harshpreeetsingh.github.io/Fieldwork/Harshpreet-Singh-Resume.pdf">Resume</a></p>

<p align="center"><a href="https://instagram.com/haxrshz"><img src="assets/matte/instagram.png" alt="Instagram" width="40" height="40"></a> &nbsp; <a href="https://www.linkedin.com/in/harshpreeetsingh"><img src="assets/matte/linkedin.png" alt="LinkedIn" width="40" height="40"></a> &nbsp; <a href="https://x.com/haxrshz"><img src="assets/matte/x.png" alt="X" width="40" height="40"></a> &nbsp; <a href="mailto:harshs7879@gmail.com"><img src="assets/matte/gmail.png" alt="Gmail" width="40" height="40"></a></p>

I build AI evaluation tools and automate release checks. I built [ThreadBrief](https://github.com/harshpreeetsingh/ThreadBrief) with n8n to sort GitHub notifications into review requests, mentions and CI alerts. I’m based in Punjab, India, and study computer science at Thapar Institute of Engineering and Technology (B.E. 2026).

## AI engineering and automation

<img src="assets/matte/n8n.png" width="92" alt="n8n"> <img src="assets/matte/githubactions.png" width="92" alt="Actions"> <img src="assets/matte/ollama.png" width="92" alt="Ollama"> <img src="assets/matte/qwen.png" width="92" alt="Qwen 2.5"> <img src="assets/matte/huggingface.png" width="92" alt="Transformers.js"> <img src="assets/matte/onnx.png" width="92" alt="ONNX"> <img src="assets/matte/baai.png" width="92" alt="BGE Small"> <img src="assets/matte/cloudflare.png" width="92" alt="Workers AI">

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

<img src="assets/matte/python.png" width="92" alt="Python"> <img src="assets/matte/fastapi.png" width="92" alt="FastAPI"> <img src="assets/matte/sqlite.png" width="92" alt="SQLite"> <img src="assets/matte/mysql.png" width="92" alt="MySQL"> <img src="assets/matte/typescript.png" width="92" alt="TypeScript"> <img src="assets/matte/react.png" width="92" alt="React"> <img src="assets/matte/docker.png" width="92" alt="Docker"> <img src="assets/matte/githubactions.png" width="92" alt="Actions">

## Coursework and other tools

### Languages and web

<img src="assets/matte/c.png" width="92" alt="C"> <img src="assets/matte/cplusplus.png" width="92" alt="C++"> <img src="assets/matte/java.png" width="92" alt="Java"> <img src="assets/matte/javascript.png" width="92" alt="JavaScript"> <img src="assets/matte/html5.png" width="92" alt="HTML5"> <img src="assets/matte/css3-shield.png" width="92" alt="CSS"> <img src="assets/matte/sass.png" width="92" alt="Sass"> <img src="assets/matte/tailwindcss.png" width="92" alt="Tailwind"> <img src="assets/matte/bootstrap.png" width="92" alt="Bootstrap"> <img src="assets/matte/nodejs.png" width="92" alt="Node.js"> <img src="assets/matte/express.png" width="92" alt="Express"> <img src="assets/matte/nextjs.png" width="92" alt="Next.js"> <img src="assets/matte/redux.png" width="92" alt="Redux"> <img src="assets/matte/wordpress.png" width="92" alt="WordPress"> <img src="assets/matte/electron.png" width="92" alt="Electron"> <img src="assets/matte/android.png" width="92" alt="Android">

### Data and machine learning

<img src="assets/matte/numpy.png" width="92" alt="NumPy"> <img src="assets/matte/pandas.png" width="92" alt="Pandas"> <img src="assets/matte/matplotlib.png" width="92" alt="Matplotlib"> <img src="assets/matte/scikitlearn.png" width="92" alt="scikit-learn"> <img src="assets/matte/tensorflow.png" width="92" alt="TensorFlow"> <img src="assets/matte/matlab.png" width="92" alt="MATLAB"> <img src="assets/matte/postgresql.png" width="92" alt="PostgreSQL"> <img src="assets/matte/mongodb.png" width="92" alt="MongoDB"> <img src="assets/matte/oracle.png" width="92" alt="Oracle"> <img src="assets/matte/firebase.png" width="92" alt="Firebase">

### Systems and development

<img src="assets/matte/linux.png" width="92" alt="Linux"> <img src="assets/matte/bash.png" width="92" alt="Bash"> <img src="assets/matte/git.png" width="92" alt="Git"> <img src="assets/matte/github.png" width="92" alt="GitHub"> <img src="assets/matte/gitlab.png" width="92" alt="GitLab"> <img src="assets/matte/postman.png" width="92" alt="Postman"> <img src="assets/matte/amazonwebservices.png" width="92" alt="AWS"> <img src="assets/matte/googlecloud.png" width="92" alt="GCP"> <img src="assets/matte/arduino.png" width="92" alt="Arduino"> <img src="assets/matte/androidstudio.png" width="92" alt="Android Studio">

### Design and media

<img src="assets/matte/figma.png" width="92" alt="Figma"> <img src="assets/matte/canva.png" width="92" alt="Canva"> <img src="assets/matte/aftereffects.png" width="92" alt="After Effects"> <img src="assets/matte/premierepro.png" width="92" alt="Premiere Pro">

## GitHub activity

<img width="100%" src="assets/activity.svg" alt="256 contributions, 15 active days, 108 stars and 31 followers">

<sub>Contributions and active days for 2026 through 29 Dec · [Devicon](https://github.com/devicons/devicon) · [Lobe Icons](https://github.com/lobehub/lobe-icons) · [Simple Icons](https://simpleicons.org/)</sub>

![Profile views](https://komarev.com/ghpvc/?username=harshpreeetsingh&label=Profile%20views&color=1f6feb&style=flat)
