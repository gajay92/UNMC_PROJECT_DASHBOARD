# 🏥 UNMC Project Management Hub

A Streamlit-powered **Kanban dashboard** for tracking Lean Six Sigma / DMAIC projects across UNMC HR and Operations.

---

## Features

- **Kanban board** across all DMAIC phases: Backlog → Define → Measure → Analyze → Improve → Control → Completed
- **Add new projects** via the sidebar form
- **Move projects** between phases — quick next-phase button or jump to any phase
- **Update status** per card: Not Started / In Progress / On Track / Off Track / Completed
- **Delete projects** with a confirmation step
- **Filter** by owner, status, department, or phase
- **Overdue / due-soon alerts** on each card
- Persistent JSON storage — no database required

---

## Repo Structure

```
unmc-project-hub/
├── app.py                        # Main Streamlit app
├── requirements.txt
├── data/
│   └── projects.json             # Persistent project store (seed data included)
├── .streamlit/
│   └── config.toml               # Theme — UNMC brand color #A32D2D
└── .github/
    └── workflows/
        └── deploy.yml            # CI: lint + validate + deploy notification
```

---

## Local Setup

```bash
# Clone the repo
git clone https://github.com/<your-org>/unmc-project-hub.git
cd unmc-project-hub

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## Deploy to Streamlit Community Cloud

1. Push this repo to GitHub (public or private).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in.
3. Click **New app** → select your repo → set **Main file path** to `app.py`.
4. Click **Deploy**.

Streamlit Cloud auto-redeploys on every push to `main`. GitHub Actions CI runs lint and seed-data validation first.

> **Note:** `data/projects.json` is stored in the repo. For multi-user production use, replace with a SharePoint list, SQLite, or a cloud key-value store so changes persist across redeploys.

---

## Pre-Loaded Projects

| Project | Phase | Status | Owner |
|---|---|---|---|
| FMLA Hub | Improve | In Progress | Matt Singh |
| Asset Management Inventory | Analyze | Off Track | Matt Singh |
| College of Dentistry Project | Backlog | Not Started | Ajay Ghanta |

---

## Built With

- [Streamlit](https://streamlit.io) 1.35+
- Python 3.11
- GitHub Actions

---

*UNMC HR Employee Relations — Internal Use Only*
