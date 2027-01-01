<img width="100%" src="assets/hero.svg" alt="Harshpreet Singh · Applied AI and backend engineering">

<p align="center"><a href="https://harshpreeetsingh.github.io/Fieldwork/portfolio.html">Portfolio</a> · <a href="https://harshpreeetsingh.github.io/Fieldwork/Harshpreet-Singh-Resume.pdf">Resume</a></p>

<p align="center"><a href="https://instagram.com/haxrshz"><img src="assets/instagram.png" alt="Instagram" width="40" height="40"></a> &nbsp; <a href="https://www.linkedin.com/in/harshpreeetsingh"><img src="assets/linkedin.webp" alt="LinkedIn" width="40" height="40"></a> &nbsp; <a href="https://x.com/haxrshz"><img src="assets/x.webp" alt="X" width="40" height="40"></a> &nbsp; <a href="mailto:harshs7879@gmail.com"><img src="assets/gmail.webp" alt="Gmail" width="40" height="40"></a> &nbsp; <a href="https://discord.gg/yzRuSd8bgT"><img src="assets/discord.webp" alt="Discord" width="40" height="40"></a></p>

I build AI evaluation tools and automate release checks. I built [ThreadBrief](https://github.com/harshpreeetsingh/ThreadBrief) with n8n to sort GitHub notifications into review requests, mentions and CI alerts. I’m based in Punjab, India, and study computer science at Thapar Institute of Engineering and Technology (B.E. 2026).

## Open source

- **[Flask-Babel #254](https://github.com/python-babel/flask-babel/pull/254)** — Fixed formatting of lazy translations and tested the same object in English and German request contexts.
- **Verity** — [Preserved pasted text](https://github.com/Wareeday/Verity-LLM-Verification/pull/24) when users exceeded a limit and [stopped blank questions](https://github.com/Wareeday/Verity-LLM-Verification/pull/25) before model generation.
- **Veyra** — [Added a regression test](https://github.com/moitrasayan007/veyra/pull/5) for missing VS Code highlighting across builtins and [documented bias broadcasting](https://github.com/moitrasayan007/veyra/pull/6).
- **R-universe** — [Accepted answer on a dependency build error](https://github.com/r-universe-org/help/discussions/774#discussioncomment-20690737).

[View merged pull requests](https://github.com/search?q=is%3Apr+author%3Aharshpreeetsingh+is%3Amerged+-user%3Aharshpreeetsingh&type=pullrequests)

## AI engineering and automation

<img src="assets/flat/n8n.png" width="92" alt="n8n"> <img src="assets/flat/githubactions.png" width="92" alt="Actions"> <img src="assets/flat/ollama.png" width="92" alt="Ollama"> <img src="assets/flat/qwen.png" width="92" alt="Qwen 2.5"> <img src="assets/flat/huggingface.png" width="92" alt="Transformers.js"> <img src="assets/flat/onnx.png" width="92" alt="ONNX"> <img src="assets/flat/baai.png" width="92" alt="BGE Small"> <img src="assets/flat/cloudflare.png" width="92" alt="Workers AI">

- **Automated evaluation** — [GitHub Actions](https://github.com/harshpreeetsingh/ReplayGate/blob/main/.github/workflows/check.yml) tests ReplayGate’s release rule on pushes and pull requests. ReplayGate flags a regression when a previously correct answer becomes a miss, even if overall accuracy improves. [Regression test](https://github.com/harshpreeetsingh/ReplayGate/blob/main/test_demo.py)
- **Embedding models** — MetricDesk matches words like “town” to CSV columns like “city” using [MiniLM in the browser](https://github.com/harshpreeetsingh/MetricDesk/blob/main/docs/inference.js) or [BGE Small on Cloudflare Workers AI](https://github.com/harshpreeetsingh/MetricDesk/blob/main/edge/worker.js).
- **Structured outputs** — In MetricDesk’s Python API, I use Ollama with Qwen 2.5 to propose a query plan. The API validates the plan and builds the SQL for SQLite. [Query validation](https://github.com/harshpreeetsingh/MetricDesk/blob/main/main.py#L161-L216)

## Selected projects

**[ReplayGate](https://github.com/harshpreeetsingh/ReplayGate)** · [See results ↗](https://github.com/harshpreeetsingh/ReplayGate/blob/main/comparison.json)

Catch regressions when prompts change. In a 30-query banking test, the larger model got seven more answers right, but p95 latency rose from 90 to 574 ms.

**[Thapar Citebook](https://github.com/harshpreeetsingh/thapar-citebook)**

Ask a question about a university rule and check the source document, section and page. The assistant flags questions the documents cannot answer.

**[MetricDesk](https://github.com/harshpreeetsingh/MetricDesk)** · [View benchmark ↗](https://github.com/harshpreeetsingh/MetricDesk/blob/main/benchmark.py)

Ask a question about a CSV and inspect the calculation. The app checks the model’s query plan before SQLite runs it.

### More projects

- [GitStore](https://github.com/harshpreeetsingh/Git-Store) — Find open-source desktop apps and install them with a package manager.
- [RowWitness](https://github.com/harshpreeetsingh/RowWitness) — Compare CSV migrations by primary key without printing sensitive row values.
- [Fieldwork](https://github.com/harshpreeetsingh/Fieldwork) — Practice six debugging interviews in your browser.

## Core stack

<img src="assets/flat/python.png" width="92" alt="Python"> <img src="assets/flat/fastapi.png" width="92" alt="FastAPI"> <img src="assets/flat/sqlite.png" width="92" alt="SQLite"> <img src="assets/flat/mysql.png" width="92" alt="MySQL"> <img src="assets/flat/typescript.png" width="92" alt="TypeScript"> <img src="assets/flat/react.png" width="92" alt="React"> <img src="assets/flat/docker.png" width="92" alt="Docker"> <img src="assets/flat/githubactions.png" width="92" alt="Actions">

## Coursework and other tools

### Languages and web

<img src="assets/flat/c.png" width="92" alt="C"> <img src="assets/flat/cplusplus.png" width="92" alt="C++"> <img src="assets/flat/java.png" width="92" alt="Java"> <img src="assets/flat/javascript.png" width="92" alt="JavaScript"> <img src="assets/flat/html5.png" width="92" alt="HTML5"> <img src="assets/flat/css3-shield.png" width="92" alt="CSS"> <img src="assets/flat/sass.png" width="92" alt="Sass"> <img src="assets/flat/tailwindcss.png" width="92" alt="Tailwind"> <img src="assets/flat/bootstrap.png" width="92" alt="Bootstrap"> <img src="assets/flat/nodejs.png" width="92" alt="Node.js"> <img src="assets/flat/express.png" width="92" alt="Express"> <img src="assets/flat/nextjs.png" width="92" alt="Next.js"> <img src="assets/flat/redux.png" width="92" alt="Redux"> <img src="assets/flat/wordpress.png" width="92" alt="WordPress"> <img src="assets/flat/electron.png" width="92" alt="Electron"> <img src="assets/flat/android.png" width="92" alt="Android">

### Data and machine learning

<img src="assets/flat/numpy.png" width="92" alt="NumPy"> <img src="assets/flat/pandas.png" width="92" alt="Pandas"> <img src="assets/flat/matplotlib.png" width="92" alt="Matplotlib"> <img src="assets/flat/scikitlearn.png" width="92" alt="scikit-learn"> <img src="assets/flat/tensorflow.png" width="92" alt="TensorFlow"> <img src="assets/flat/matlab.png" width="92" alt="MATLAB"> <img src="assets/flat/postgresql.png" width="92" alt="PostgreSQL"> <img src="assets/flat/mongodb.png" width="92" alt="MongoDB"> <img src="assets/flat/oracle.png" width="92" alt="Oracle"> <img src="assets/flat/firebase.png" width="92" alt="Firebase">

### Systems and development

<img src="assets/flat/linux.png" width="92" alt="Linux"> <img src="assets/flat/bash.png" width="92" alt="Bash"> <img src="assets/flat/git.png" width="92" alt="Git"> <img src="assets/flat/github.png" width="92" alt="GitHub"> <img src="assets/flat/gitlab.png" width="92" alt="GitLab"> <img src="assets/flat/postman.png" width="92" alt="Postman"> <img src="assets/flat/amazonwebservices.png" width="92" alt="AWS"> <img src="assets/flat/googlecloud.png" width="92" alt="GCP"> <img src="assets/flat/arduino.png" width="92" alt="Arduino"> <img src="assets/flat/androidstudio.png" width="92" alt="Android Studio">

### Design and media

<img src="assets/flat/figma.png" width="92" alt="Figma"> <img src="assets/flat/canva.png" width="92" alt="Canva"> <img src="assets/flat/aftereffects.png" width="92" alt="After Effects"> <img src="assets/flat/premierepro.png" width="92" alt="Premiere Pro">

## GitHub activity

<img width="100%" src="assets/activity.svg" alt="311 contributions, 16 active days, 108 stars and 30 followers">

<sub>Contributions and active days over the last 70 days through 01 Jan 2027 · [Devicon](https://github.com/devicons/devicon) · [Lobe Icons](https://github.com/lobehub/lobe-icons) · [Simple Icons](https://simpleicons.org/)</sub>

![Profile views](https://komarev.com/ghpvc/?username=harshpreeetsingh&label=Profile%20views&color=1f6feb&style=flat)
