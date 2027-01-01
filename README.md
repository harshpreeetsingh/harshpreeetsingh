<img width="100%" src="assets/hero.svg" alt="Harshpreet Singh · Applied AI, systems and backend">

<p align="center"><a href="https://harshpreeetsingh.github.io/Fieldwork/portfolio.html">Portfolio</a> · <a href="https://harshpreeetsingh.github.io/Fieldwork/Harshpreet-Singh-Resume.pdf">Resume</a></p>

<p align="center"><a href="https://instagram.com/haxrshz"><img src="assets/instagram.png" alt="Instagram" width="40" height="40"></a> &nbsp; <a href="https://www.linkedin.com/in/harshpreeetsingh"><img src="assets/linkedin.webp" alt="LinkedIn" width="40" height="40"></a> &nbsp; <a href="https://x.com/haxrshz"><img src="assets/x.webp" alt="X" width="40" height="40"></a> &nbsp; <a href="mailto:harshs7879@gmail.com"><img src="assets/gmail.webp" alt="Gmail" width="40" height="40"></a> &nbsp; <a href="https://discord.gg/yzRuSd8bgT"><img src="assets/discord.webp" alt="Discord" width="40" height="40"></a></p>

Final-year CSE student at Thapar Institute of Engineering and Technology (B.E. 2026), based in Punjab. I build evaluation tools for LLM changes, local inference utilities in Rust, and backend services that check model output before it runs.

I also built [ThreadBrief](https://github.com/harshpreeetsingh/ThreadBrief) with n8n to sort GitHub notifications into review requests, mentions and CI alerts.

## Selected projects

- **[ReplayGate](https://github.com/harshpreeetsingh/ReplayGate)** — Holds a release when a prompt or model change turns a previously correct ticket into a miss; on 30 BANKING77 queries, Qwen 2.5 Coder 7B scored 29/30 against 22/30 for 0.5B, with p95 rising from 90 ms to 574 ms. [Results](https://github.com/harshpreeetsingh/ReplayGate/blob/main/comparison.json) · [CI](https://github.com/harshpreeetsingh/ReplayGate/blob/main/.github/workflows/check.yml) · [Regression test](https://github.com/harshpreeetsingh/ReplayGate/blob/main/test_demo.py)
- **[MetricDesk](https://github.com/harshpreeetsingh/MetricDesk)** — Maps a CSV question onto columns with MiniLM or BGE Small, then validates an Ollama/Qwen query plan before SQLite runs the aggregate. [MiniLM in the browser](https://github.com/harshpreeetsingh/MetricDesk/blob/main/docs/inference.js) · [BGE Small on Workers AI](https://github.com/harshpreeetsingh/MetricDesk/blob/main/edge/worker.js) · [Query validation](https://github.com/harshpreeetsingh/MetricDesk/blob/main/main.py#L161-L216) · [Benchmark](https://github.com/harshpreeetsingh/MetricDesk/blob/main/benchmark.py)
- **[Flash](https://github.com/harshpreeetsingh/Flash)** — Indexes local `.txt` and `.md` notes with MiniLM through Ollama and ranks matches by cosine similarity.
- **[Forge](https://github.com/harshpreeetsingh/Forge)** — Lists installed Ollama models and times generation at temperature 0 with a 128-token cap.
- **[Phantom](https://github.com/harshpreeetsingh/Phantom)** — Runs a reviewed shell task in a disposable Alpine container with no host mounts, network or package downloads.
- **[GitStore](https://github.com/harshpreeetsingh/Git-Store)** — Catalog of open-source apps, with desktop installs through WinGet, Homebrew or Flatpak. [Browse apps](https://harshpreeetsingh.github.io/Git-Store/app/)

## Rust systems and local inference

- [Hydra](https://github.com/harshpreeetsingh/Hydra) — Splits a batch of prompts across trusted Ollama workers with a shared work queue.
- [Ghost](https://github.com/harshpreeetsingh/Ghost) — Watches a folder and hands each settled file to a local program, recording successful deliveries in SQLite.
- [Synapse](https://github.com/harshpreeetsingh/Synapse) — Durable local mailbox for JSON messages between trusted processes, with SQLite writes and explicit acknowledgements.
- [Relay](https://github.com/harshpreeetsingh/Relay) — One-shot encrypted file drop between two machines, capped at 16 MiB of plaintext.
- [TimeMachine](https://github.com/harshpreeetsingh/TimeMachine) — Saves a working file into local SQLite history and restores an earlier copy after an overwrite or deletion.
- [Pulse](https://github.com/harshpreeetsingh/Pulse) — Rolling CPU and memory trace for a 40-column terminal, sampled once a second.

## Other projects

- [Qwenlaude](https://github.com/harshpreeetsingh/Qwenlaude) — Notes from running Claude Code against local Qwen on a Mac through Ollama, including the failures and the launcher I kept.
- [Fieldwork](https://github.com/harshpreeetsingh/Fieldwork) — Six debugging interviews in the browser, from label leakage to retry budgets.
- [RowWitness](https://github.com/harshpreeetsingh/RowWitness) — Compares CSV snapshots by primary key and reports changed columns without printing row values.
- [PRTC Alert](https://github.com/harshpreeetsingh/PRTC-Alert) — Lists reported PRTC, PUNBUS and Punjab Roadways disruptions for Punjab commuters.

## Open source

- **[Flask-Babel #254](https://github.com/python-babel/flask-babel/pull/254)** — Fixed formatting of lazy translations and tested the same object in English and German request contexts.
- **Verity** — [Preserved pasted text](https://github.com/Wareeday/Verity-LLM-Verification/pull/24) when users exceeded a limit and [stopped blank questions](https://github.com/Wareeday/Verity-LLM-Verification/pull/25) before model generation.
- **Veyra** — [Added a regression test](https://github.com/moitrasayan007/veyra/pull/5) for missing VS Code highlighting across builtins and [documented bias broadcasting](https://github.com/moitrasayan007/veyra/pull/6).
- **R-universe** — [Accepted answer on a dependency build error](https://github.com/r-universe-org/help/discussions/774#discussioncomment-20690737).

[View merged pull requests](https://github.com/search?q=is%3Apr+author%3Aharshpreeetsingh+is%3Amerged+-user%3Aharshpreeetsingh&type=pullrequests)

## Stack

Python, Rust, TypeScript, SQL, FastAPI, SQLite, Ollama, Qwen, MiniLM, Docker, GitHub Actions, React, Linux.

## Contact

[Email](mailto:harshs7879@gmail.com) · [LinkedIn](https://www.linkedin.com/in/harshpreeetsingh) · [GitHub](https://github.com/harshpreeetsingh) · [Discord](https://discord.gg/yzRuSd8bgT)

## GitHub activity

<img width="100%" src="assets/activity.svg" alt="311 contributions, 16 active days, 108 stars and 30 followers">

<sub>Contributions and active days over the last 70 days through 01 Jan 2027</sub>

![Profile views](https://komarev.com/ghpvc/?username=harshpreeetsingh&label=Profile%20views&color=1f6feb&style=flat)
