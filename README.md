# Krutik Tikam 👋

**Entry-level Python / Backend & AI-ML Developer** · also open to Full-Stack, Data Analysis and QA roles
📍 Thane West, Mumbai · Remote (India) · Available for full-time roles from January 2027

[LinkedIn](https://www.linkedin.com/in/krutik-tikam-95339b286/) · [Portfolio](https://krutiktikam.github.io/portfolio-website/) · [Email](mailto:krutiktikam7@gmail.com)

B.Sc. Computer Science (AI & ML), 2026 · Intern at Talent Corner (Flask, PostgreSQL, React/Node.js) · Football event tagging at Hudl India

---

## 📌 Flagship projects

| Project | What it does | Proof | Architecture |
| :-- | :-- | :-- | :-- |
| **[AURA HUD](https://github.com/krutiktikam/AURA-HUD)** | Windows desktop AI assistant with local LLM chat | 133 tests, CI on every PR, token-protected loopback API | Tauri v2 → FastAPI → Ollama |
| **[Sports Analyser](https://github.com/krutiktikam/Sports-Analyser)** | Tracks players in soccer broadcast video | 84.4% mAP@50 (validation split), 92.0% on players | YOLOv8 → tracker → homography |
| **[OmniMath-Local](https://github.com/krutiktikam/omni-math)** | Local math and code reasoning back end | 18 checks passing on main | Retrieval → LLM → verification |
| **[PokéArchitect](https://github.com/krutiktikam/poke-architect)** | Pokémon team builder and battle analytics | 30+ REST endpoints, 1,000+ species | React → FastAPI → PostgreSQL |

## 🧩 Skills, with where I used them

| Area | Skills | Evidence |
| :-- | :-- | :-- |
| Back end | Python, FastAPI, Flask, REST | AURA HUD, PokéArchitect, internship |
| Front end / desktop | React, TypeScript, Rust, Tauri | AURA HUD, PokéArchitect |
| Data | PostgreSQL, SQLite, XGBoost, Streamlit | Internship, Football Any-latics |
| AI / ML | PyTorch, YOLOv8, OpenCV, Ollama, ChromaDB | Sports Analyser, OmniMath |
| Testing | pytest, cargo test, Ruff, Clippy, GitHub Actions, Postman | AURA HUD, internship |
| Learning | Docker, ML evaluation, Power BI / Tableau (ExcelR, in progress), Japanese (beginner) | |

## 🔨 Currently building

- **OmniMath-Local:** a correctness evaluation (it has tests, not yet an accuracy score).
- **AURA HUD:** README with screenshots and measured benchmarks, then an installable build.

---

## 🗺️ How they work

**AURA HUD**
```mermaid
flowchart LR
    U[User] --> UI[React UI<br/>Tauri v2 / Rust shell]
    UI -->|per-session bearer token| API[FastAPI<br/>loopback only]
    API --> LLM[Ollama local model]
    API -.->|opt-in| C[Clipboard history]
```

**Sports Analyser**
```mermaid
flowchart LR
    A[Broadcast frame] --> B[YOLOv8 detection]
    B --> C[Tracker: IoU + MobileNetV3 re-ID<br/>team clustering, camera motion]
    C --> D[Homography<br/>105 x 68 m pitch]
    D --> E[Speeds, CSV / JSON export]
```

**OmniMath-Local**
```mermaid
flowchart LR
    Q[Query] --> API[FastAPI]
    API --> R[(ChromaDB retrieval)]
    R --> M[DeepSeek-R1 1.5B<br/>via Ollama]
    M --> V{Check}
    V -->|math| S[SymPy]
    V -->|code| L[ast + Ruff]
    S --> O[Response]
    L --> O
```

---

## 📊 Project status

| Project | Tests / CI | Evaluation | Delivery |
| :-- | :-- | :-- | :-- |
| AURA HUD | ✅ 133 tests, CI | ⬜ Benchmarks pending | ⬜ Not packaged yet |
| Sports Analyser | Not listed | ✅ Detection mAP | Source on GitHub |
| OmniMath-Local | ✅ 18 checks | ⬜ Accuracy pending | Source on GitHub |
| PokéArchitect | Not listed | Not applicable | ✅ Deployed (Vercel + Render) |
| [Football Any-latics](https://github.com/krutiktikam/footbal-anylatics-project) | Not listed | ⬜ No accuracy evaluation | Source on GitHub |
| [Robotic Arm RL](https://github.com/krutiktikam/blender-robotic-arm-simulation) | Not listed | Small-scale PPO run (10,000 steps) | Source on GitHub |
| [NeuroRehab-BCI](https://github.com/krutiktikam/BCI-MotorImagery-Pipeline) | Not listed | ⬜ Baseline model only | Source on GitHub |
| [Blender MCP](https://github.com/krutiktikam/Blender-MCP-Server) (extends open source) | Not listed | Not listed | 🔨 In progress |

## 📈 GitHub activity

<!-- DYNAMIC: these SVGs are generated in YOUR profile repo (krutiktikam/krutiktikam)
     by .github/workflows/profile-cards.yml. Run that workflow once before publishing. -->
![GitHub stats](./profile/stats.svg)
![Top languages](./profile/top-langs.svg)
![Contribution streak](./profile/streak.svg)

## 🧪 How I work

I build with AI coding agents. One branch is one task, every PR carries raw command output and a "Not verified" section, CI is the merge gate, and I do the commits and pushes myself.

## 🏆 Certifications

DeepLearning.AI Machine Learning Specialization · AWS Data Engineering for Generative AI Applications · AWS Connecting Systems and Machines for Industrial Manufacturing · Microsoft Azure Cloud Computing (SDP) · ExcelR Data Analytics (in progress)
