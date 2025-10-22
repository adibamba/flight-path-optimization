# ✈️ Cloud-Based Flight Path Optimization System

A hybrid optimization platform that computes fuel‑efficient aircraft routes under operational and weather constraints. Built with Python, Streamlit, Pyomo/PuLP, and optional Azure services for secure storage and CI/CD.

[![Python](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-app-red)](https://streamlit.io/)
[![Pyomo](https://img.shields.io/badge/pyomo-optimization-brightgreen)](http://www.pyomo.org/)
[![CI](https://img.shields.io/github/actions/workflow/status/your-org/your-repo/python-app.yml?label=CI)](.github/workflows/python-app.yml)

---

## 🧭 Table of Contents
1. Project Overview
2. System Architecture
3. Objectives
4. Project Workflow
5. Setup & Installation
6. Usage
7. Azure Integration (Optional)
8. Folder Structure
9. Technologies
10. Example Data & Output
11. Testing & CI
12. Troubleshooting
13. Roadmap
14. License

---

## 🛫 Project Overview
This project demonstrates how mathematical optimization (Pyomo/PuLP) and a lightweight web UI (Streamlit) can be combined to compute efficient flight paths and visualize trade‑offs (fuel, ETA, constraints). It runs locally and optionally integrates with Azure for secure storage and automation.

Key features:
- Build/solve an optimization model (minimize fuel/time).
- Interactive Streamlit dashboard for experiments.
- Optional Azure Blob for data, GitHub Actions for CI.
- Reproducible environment (Python 3.10 + venv).

---

## 🏗️ System Architecture
![Architecture](docs/images/architecture.png)

## 🖼️ Screenshots
- UI (Streamlit):  
  <img src="docs/images/ui-screenshot.png" alt="Streamlit UI" width="700">

- Example Results:  
  <img src="docs/images/results-chart.png" alt="Optimization Results" width="700">

Layers:
- User Interface (Streamlit)
- Optimization Engine (Pyomo/PuLP) with route/fuel + weather constraints
- Data Storage (CSV / Azure Blob)
- Security (env vars, optional Azure Key Vault)
- CI/CD + Monitoring (GitHub Actions, optional Azure Monitor)

---

## 🎯 Objectives
- Develop a model that minimizes total fuel (and/or ETA).
- Provide a simple, interactive UI for inputs/visuals.
- Securely store data/secrets when using cloud services.
- Automate tests and builds via GitHub Actions.

---

## 🔄 Project Workflow
1) Data Preparation → CSVs and/or cloud blobs  
2) Modeling → Pyomo/PuLP optimization model  
3) Interface → Streamlit dashboard  
4) Automation → GitHub Actions CI  
5) Azure Integration → Blob storage, (optional) Key Vault  
6) Visualization → Charts/tables for optimized routes

---

## 🧰 Setup & Installation (Windows)

Prerequisites:
- Python 3.10 (recommended)
- Git, VS Code

Clone and set up a virtual environment:
```bash
git clone https://github.com/yourusername/flight-path-optimization.git
cd flight-path-optimization

# Create venv (Windows)
py -3.10 -m venv venv

# Activate
# PowerShell:
.\venv\Scripts\Activate.ps1
# or Git Bash:
source venv/Scripts/activate

# Upgrade tooling and install deps
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

---

## ▶️ Usage

Run the Streamlit app:
```bash
# From the project root with venv active
python -m streamlit run src/api/app.py
```

Optional: run a quick import test:
```bash
python -c "from src.model.optimization_model import optimize_flight_path; print(optimize_flight_path())"
```

---

## ☁️ Azure Integration (Optional)

Environment variable (use .env with python-dotenv or export directly):

```
AZURE_STORAGE_CONNECTION_STRING=your-connection-string
```

Upload/download helpers:
```python
from src.azure.azure_blob import upload_file, download_blob
upload_file("data/flight_routes.csv", "routes", "flight_routes.csv")
download_blob("routes", "flight_routes.csv", "downloads/flight_routes.csv")
```

Security tips:
- Prefer environment variables (or Azure Key Vault) for secrets.
- Never commit secrets to Git.

---

## 📁 Folder Structure
```
flight-path-optimization/
├─ data/
│  └─ flight_routes.csv
├─ docs/
│  └─ architecture.png
├─ src/
│  ├─ api/
│  │  └─ app.py                # Streamlit UI
│  ├─ model/
│  │  └─ optimization_model.py # Optimization logic (Pyomo/PuLP)
│  └─ azure/
│     └─ azure_blob.py         # Blob helpers
├─ .github/workflows/
│  └─ python-app.yml           # CI pipeline (pytest)
├─ .vscode/
│  └─ settings.json            # Interpreter/test config
├─ requirements.txt
└─ README.md
```

---

## 🧪 Technologies
- Python 3.10, Streamlit, Pyomo, PuLP
- pandas, numpy, matplotlib
- python-dotenv
- azure-storage-blob, azure-identity (optional)
- pytest
- GitHub Actions
- Gurobi Solver

---

## 🗂️ Example Data & Output

Sample CSV (data/flight_routes.csv):
```
route_id,legs,eta_hours,fuel_estimate,notes
R1,3,2.0,500,"via A,B,C"
R2,4,2.5,520,"longer but avoids weather"
R3,2,1.8,540,"shorter, more fuel"
```

Typical outputs (in app):
- Best route vs. alternatives
- Fuel and ETA comparisons
- Constraint diagnostics

---

## ✅ Testing & CI

Run tests locally:
```bash
pytest
```

CI runs on push/PR to main via .github/workflows/python-app.yml.

---

## 🛠️ Troubleshooting

- Streamlit not found:
  - Ensure venv is active, then `python -m pip install -r requirements.txt`
  - Run via `python -m streamlit run src/api/app.py`

- Build errors (e.g., pyarrow):
  - Use Python 3.10 and latest pip: `python -m pip install --upgrade pip setuptools wheel`
  - If needed: `python -m pip install --only-binary=:all: pyarrow`

- Solver dependencies:
  - PuLP ships with CBC by default; GLPK is optional.
  - On Windows, consider Chocolatey or conda for GLPK if required.

- Imports fail (package style):
  - Ensure you run from project root
  - Add package markers if missing: `src/__init__.py`, `src/model/__init__.py`

---

## 🗺️ Roadmap
- Add real Pyomo model with weather constraints
- Map visualization for routes
- Result caching and scenario comparison
- Optional deployment to Azure App Service

---

## 📜 License
MIT License. See LICENSE for details.