# Hi, I'm Krutik Tikam 👋

### Junior AI/ML & Backend Developer · Local LLMs, RAG & Computer Vision

<p>
  <a href="https://www.linkedin.com/in/krutik-tikam-95339b286/"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:krutiktikam7@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://krutiktikam.github.io/portfolio-website/#ai"><img src="https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <img src="https://img.shields.io/badge/Location-Mumbai,%20India-ED1C24?style=for-the-badge&logo=googlemaps&logoColor=white" alt="Location" />
</p>

🟢 **Open to junior AI/ML, backend and data analyst roles (remote or Mumbai), including contract work.**

---

### 🔭 Currently Working On

- **AURA HUD:** showcase README with screenshots and measured benchmarks, then an installable build.
- **OmniMath-Local:** adding a correctness evaluation (right now it has tests, not an accuracy score).

### 👨‍💻 About Me

- 🎓 **B.Sc. Computer Science** (AI & ML), class of 2026.
- 🧠 **Focus:** AI systems that run on consumer hardware, with tests and CI around them.
- 🛠️ **Experience:** Software engineering intern, Dec 2025 to Feb 2026 (Flask, PostgreSQL, React/Node.js); football match-event tagging at Hudl India (Wyscout), Aug to Oct 2026.
- 📚 **Learning:** Docker, ML evaluation, Japanese (beginner).

---

### 🚀 Key Projects

| Project | What it is and what I can show | Tech Stack |
| :--- | :--- | :--- |
| **[AURA HUD](https://github.com/krutiktikam/AURA-HUD)** | Windows desktop AI assistant (not packaged yet): Dynamic-Island-style UI, Rust/Tauri v2 shell, FastAPI backend, local Ollama chat. Backend is loopback-only with a per-session bearer token on every route, and a test fails if any route is unauthenticated. Clipboard history is opt-in, and the default is pinned by a test. **CI on every PR** (ruff, pytest, UI build, clippy, cargo test); **133 tests passing**. | `Tauri v2` `Rust` `React` `FastAPI` `Ollama` `GitHub Actions` |
| **[Sports Analyser](https://github.com/krutiktikam/Sports-Analyser)** | Soccer broadcast tracking. Fine-tuned YOLOv8 (**84.4% mAP@50** on the validation split, **92.0%** on players), a tracker using MobileNetV3 re-ID embeddings and camera-motion compensation, and homography onto a 105 x 68 m pitch. Fixed a frame-skip bug that inflated sprint speeds (max was above 65 km/h, now 36 km/h). | `YOLOv8` `PyTorch` `OpenCV` `MobileNetV3` |
| **[OmniMath-Local](https://github.com/krutiktikam/omni-math)** | Local math and code reasoning backend: DeepSeek-R1 1.5B via Ollama, ChromaDB retrieval, SymPy verification of derivatives and polynomial equations, `ast` and Ruff checks on generated code. **18 checks passing on main**, including a guard test that fails if any `://localhost` URL appears in tracked Python files. <!-- TODO: re-add 12,393 chunks, 2.06 s latency and 1.8 GB GPU memory ONLY after a benchmark script is committed. --> | `FastAPI` `ChromaDB` `Ollama` `SymPy` |
| **[PokéArchitect](https://github.com/krutiktikam/poke-architect)** | Full-stack Pokémon team builder and battle analytics app: React frontend on Vercel, FastAPI + PostgreSQL backend on Render, 30+ REST endpoints, 1,000+ species. | `FastAPI` `React` `PostgreSQL` |
| **[Football Any-latics](https://github.com/krutiktikam/footbal-anylatics-project)** | Match outcome pipeline: scraper, SQLite, feature engineering, XGBoost home/draw/away probabilities, Streamlit dashboard. No accuracy evaluation yet. | `Python` `XGBoost` `SQLite` `Streamlit` |
| **[Robotic Arm RL](https://github.com/krutiktikam/blender-robotic-arm-simulation)** | Gymnasium environment around a 5-DOF Blender arm; PPO policy (Stable-Baselines3, 10,000 timesteps, small-scale run); headless at **700–850 FPS**. | `Python` `Gymnasium` `PPO` `Blender` |
| **[NeuroRehab-BCI](https://github.com/krutiktikam/BCI-MotorImagery-Pipeline)** | 4-class EEG motor-imagery pipeline: preprocessing, EEGNet, LSL simulator, FastAPI server. Baseline model only, still being improved. | `PyTorch` `EEGNet` `MNE` `FastAPI` |

**In progress:** [Blender MCP](https://github.com/krutiktikam/Blender-MCP-Server), an extension of an open-source MCP server (see the repo for what I added).

---

### 🧪 How I Work

I build with AI coding agents, and I keep a process around them so I can trust the result:

- One branch = one task. Every PR carries raw command output as evidence and a **"Not verified"** section.
- Deterministic checks first (`check.ps1`, pre-commit hook, CI), written rules last.
- The model that writes the code is not the one that reviews it, and no AI reviewer is a merge gate. CI is.
- Agents never commit or push; my own terminal is the ground truth.

---

### 🗺️ How Sports Analyser Works

```mermaid
flowchart LR
    A[Broadcast frame] --> B[YOLOv8 detection]
    B --> C[Fused tracker<br/>IoU + MobileNetV3 re-ID<br/>CIELAB team clustering<br/>camera-motion compensation]
    C --> D[Homography to<br/>105 x 68 m pitch]
    D --> E[Speeds in km/h<br/>CSV / JSON export]
```

---

### 🛠️ Languages & Tools

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🤖 AI / ML & Databases</h4>
      <img src="https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=flat-square&logo=PyTorch&logoColor=white" alt="PyTorch" />
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" />
      <img src="https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=flat-square&logo=scikit-learn&logoColor=white" alt="scikit-learn" />
      <img src="https://img.shields.io/badge/pandas-%23150458.svg?style=flat-square&logo=pandas&logoColor=white" alt="Pandas" />
      <img src="https://img.shields.io/badge/numpy-%23013243.svg?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
      <img src="https://img.shields.io/badge/Ollama-8257E6?style=flat-square" alt="Ollama" />
      <img src="https://img.shields.io/badge/PostgreSQL-316192?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
      <img src="https://img.shields.io/badge/SQLite-074D5B?style=flat-square" alt="SQLite" />
    </td>
    <td width="50%" valign="top">
      <h4>⚙️ Backend & Systems</h4>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
      <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=FastAPI&logoColor=white" alt="FastAPI" />
      <img src="https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white" alt="Flask" />
      <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js" />
      <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust" />
      <img src="https://img.shields.io/badge/Tauri-%2324C7C7?style=flat-square&logo=tauri-app&logoColor=white" alt="Tauri" />
      <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=white" alt="React" />
      <img src="https://img.shields.io/badge/TypeScript-007ACC?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
      <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white" alt="GitHub Actions" />
    </td>
  </tr>
</table>

---

### 🏆 Certifications

Exam-based certificates (these show learning, not hands-on cloud work):

- **Cloud:** AWS Data Engineering for Generative AI Applications · AWS Connecting Systems and Machines for Industrial Manufacturing · Microsoft Azure Cloud Computing (SDP)
- **Machine Learning:** DeepLearning.AI Machine Learning Specialization · TensorFlow Developer Certificate
- **In progress:** ExcelR Data Analytics
