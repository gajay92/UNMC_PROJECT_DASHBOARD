"""
UNMC Project Management Hub
Lean Six Sigma / DMAIC Pipeline Tracker
Built with Streamlit | HR Employee Relations
"""

import streamlit as st
import json
import os
import uuid
from datetime import datetime, date

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="UNMC Project Hub",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Constants ──────────────────────────────────────────────────────────────────
DATA_FILE = "data/projects.json"

PHASES = ["Backlog", "Define", "Measure", "Analyze", "Improve", "Control", "Completed"]

PHASE_COLORS = {
    "Backlog":   "#6c757d",
    "Define":    "#A32D2D",
    "Measure":   "#c0392b",
    "Analyze":   "#e67e22",
    "Improve":   "#2980b9",
    "Control":   "#27ae60",
    "Completed": "#2c3e50",
}

STATUS_OPTIONS = ["Not Started", "In Progress", "On Track", "Off Track", "Completed"]

STATUS_COLORS = {
    "Not Started": "#95a5a6",
    "In Progress": "#2980b9",
    "On Track":    "#27ae60",
    "Off Track":   "#e74c3c",
    "Completed":   "#2c3e50",
}

STATUS_ICONS = {
    "Not Started": "⬜",
    "In Progress": "🔵",
    "On Track":    "✅",
    "Off Track":   "🔴",
    "Completed":   "✔️",
}

DEPARTMENTS = [
    "Human Resources",
    "Employee Relations",
    "IT / DevOps",
    "Research",
    "Finance",
    "Facilities",
    "College of Dentistry",
    "Operations",
    "Compliance",
    "Other",
]

# ── Data helpers ───────────────────────────────────────────────────────────────
def load_projects() -> list:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_projects(projects: list) -> None:
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(projects, f, indent=2, default=str)


def get_next_phase(current: str) -> str:
    idx = PHASES.index(current) if current in PHASES else 0
    return PHASES[min(idx + 1, len(PHASES) - 1)]


def days_until(target_str: str) -> int | None:
    try:
        t = date.fromisoformat(target_str)
        return (t - date.today()).days
    except Exception:
        return None


# ── Session state ──────────────────────────────────────────────────────────────
if "projects" not in st.session_state:
    st.session_state.projects = load_projects()
if "confirm_delete" not in st.session_state:
    st.session_state.confirm_delete = None
if "edit_project" not in st.session_state:
    st.session_state.edit_project = None


# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Sidebar dark theme */
[data-testid="stSidebar"] {
    background: #1a1a2e !important;
}
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #e8e8e8 !important;
}
[data-testid="stSidebar"] .stTextInput input,
[data-testid="stSidebar"] .stTextArea textarea {
    background: #16213e !important;
    color: #ffffff !important;
    border: 1px solid #3a3a5c !important;
    border-radius: 6px !important;
}
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: #16213e !important;
    color: #ffffff !important;
    border: 1px solid #3a3a5c !important;
}
[data-testid="stSidebar"] .stDateInput input {
    background: #16213e !important;
    color: #ffffff !important;
    border: 1px solid #3a3a5c !important;
}

/* Phase column headers */
.phase-header {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    text-align: center;
    padding: 10px 6px;
    border-radius: 8px 8px 0 0;
    margin-bottom: 6px;
}

/* Metric tiles */
.metric-tile {
    background: white;
    border-left: 5px solid #A32D2D;
    border-radius: 8px;
    padding: 14px 18px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    margin-bottom: 4px;
}

/* Status badge */
.status-pill {
    display: inline-block;
    padding: 3px 11px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
    color: white;
    letter-spacing: 0.3px;
}

/* Empty lane */
.empty-lane {
    border: 2px dashed #d0d0d0;
    border-radius: 8px;
    padding: 24px 8px;
    text-align: center;
    color: #bbb;
    font-size: 12px;
    margin-top: 2px;
}

/* Overdue warning */
.overdue-warn {
    font-size: 11px;
    color: #e74c3c;
    font-weight: 600;
}
.due-soon {
    font-size: 11px;
    color: #e67e22;
    font-weight: 600;
}
.on-time {
    font-size: 11px;
    color: #27ae60;
}

button[kind="secondary"] {
    border-radius: 6px !important;
    font-size: 12px !important;
}
</style>
""", unsafe_allow_html=True)


# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="background: linear-gradient(135deg, #A32D2D 0%, #6e1a1a 100%);
            padding: 22px 30px; border-radius: 14px; color: white; margin-bottom: 22px;
            box-shadow: 0 4px 16px rgba(163,45,45,0.3);">
  <div style="display:flex; align-items:center; gap:12px;">
    <span style="font-size:32px">🏥</span>
    <div>
      <h2 style="margin:0; font-size:24px; font-weight:800; letter-spacing:-0.3px;">
        UNMC Project Management Hub
      </h2>
      <p style="margin:4px 0 0; opacity:.80; font-size:13px;">
        Lean Six Sigma · DMAIC Pipeline Tracker &nbsp;|&nbsp;
        Last updated: {datetime.now().strftime("%B %d, %Y %I:%M %p")}
      </p>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ── Metrics ────────────────────────────────────────────────────────────────────
all_projects = st.session_state.projects
total        = len(all_projects)
completed_n  = sum(1 for p in all_projects if p.get("phase") == "Completed")
active_n     = sum(1 for p in all_projects if p.get("phase") not in ("Backlog", "Completed"))
on_track_n   = sum(1 for p in all_projects if p.get("status") in ("On Track",))
off_track_n  = sum(1 for p in all_projects if p.get("status") == "Off Track")
backlog_n    = sum(1 for p in all_projects if p.get("phase") == "Backlog")

m_cols = st.columns(5)
metrics = [
    ("Total Projects",  total,       "#A32D2D"),
    ("Active",          active_n,    "#2980b9"),
    ("On Track",        on_track_n,  "#27ae60"),
    ("Off Track",       off_track_n, "#e74c3c"),
    ("Completed",       completed_n, "#2c3e50"),
]
for col, (label, val, color) in zip(m_cols, metrics):
    col.markdown(f"""
    <div class="metric-tile">
      <p style="margin:0;font-size:10px;color:#999;text-transform:uppercase;letter-spacing:.6px">{label}</p>
      <p style="margin:3px 0 0;font-size:28px;font-weight:800;color:{color};line-height:1">{val}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='margin-bottom:20px'></div>", unsafe_allow_html=True)


# ── Sidebar — Add Project + Filters ───────────────────────────────────────────
with st.sidebar:
    st.markdown("## ➕ New Project")
    st.markdown("---")

    with st.form("add_project_form", clear_on_submit=True):
        p_name    = st.text_input("Project Name *")
        p_owner   = st.text_input("Project Owner *")
        p_sponsor = st.text_input("Executive Sponsor")
        p_dept    = st.selectbox("Department", DEPARTMENTS)
        p_phase   = st.selectbox("Starting Phase", PHASES, index=0)
        p_status  = st.selectbox("Status", STATUS_OPTIONS, index=0)
        p_start   = st.date_input("Start Date", value=date.today())
        p_target  = st.date_input("Target Completion")
        p_desc    = st.text_area("Background / Description", height=80)
        p_team    = st.text_input("Team Members (comma-separated)")

        if st.form_submit_button("Add Project", use_container_width=True):
            if not p_name.strip() or not p_owner.strip():
                st.error("Project Name and Owner are required.")
            else:
                new_proj = {
                    "id":           str(uuid.uuid4()),
                    "name":         p_name.strip(),
                    "owner":        p_owner.strip(),
                    "sponsor":      p_sponsor.strip(),
                    "department":   p_dept,
                    "phase":        p_phase,
                    "status":       p_status,
                    "start_date":   str(p_start),
                    "target_date":  str(p_target),
                    "description":  p_desc.strip(),
                    "team_members": [t.strip() for t in p_team.split(",") if t.strip()],
                    "created_at":   str(date.today()),
                }
                st.session_state.projects.append(new_proj)
                save_projects(st.session_state.projects)
                st.success(f"✅ '{p_name}' added to {p_phase}!")
                st.rerun()

    st.markdown("---")
    st.markdown("### 🔍 Filters")
    f_owner  = st.text_input("Owner", placeholder="e.g. Matt Singh")
    f_status = st.multiselect("Status", STATUS_OPTIONS)
    f_dept   = st.multiselect("Department", DEPARTMENTS)
    f_phase  = st.multiselect("Phase", PHASES)

    st.markdown("---")
    st.markdown(
        "<p style='font-size:11px;color:#666;text-align:center'>"
        "UNMC HR Employee Relations<br>Built with Streamlit</p>",
        unsafe_allow_html=True
    )


# ── Filter logic ───────────────────────────────────────────────────────────────
def apply_filters(projects: list) -> list:
    out = projects
    if f_owner:
        out = [p for p in out if f_owner.lower() in p.get("owner", "").lower()]
    if f_status:
        out = [p for p in out if p.get("status") in f_status]
    if f_dept:
        out = [p for p in out if p.get("department") in f_dept]
    if f_phase:
        out = [p for p in out if p.get("phase") in f_phase]
    return out


visible = apply_filters(st.session_state.projects)

# Active filter badge
active_filters = [x for x in [f_owner, f_status, f_dept, f_phase] if x]
if active_filters:
    st.info(f"🔍 Filters active — showing {len(visible)} of {total} projects")


# ── Kanban Board ───────────────────────────────────────────────────────────────
board_cols = st.columns(len(PHASES))

for col, phase in zip(board_cols, PHASES):
    color         = PHASE_COLORS[phase]
    phase_projs   = [p for p in visible if p.get("phase") == phase]
    count         = len(phase_projs)

    with col:
        # Phase header
        st.markdown(f"""
        <div class="phase-header" style="background:{color};color:white;">
            {phase}<br>
            <span style="font-size:20px;font-weight:900;line-height:1.2">{count}</span>
        </div>
        """, unsafe_allow_html=True)

        # Empty state
        if not phase_projs:
            st.markdown('<div class="empty-lane">No projects</div>', unsafe_allow_html=True)
            continue

        # Project cards
        for project in phase_projs:
            pid        = project["id"]
            status     = project.get("status", "Not Started")
            s_color    = STATUS_COLORS.get(status, "#999")
            s_icon     = STATUS_ICONS.get(status, "⬜")
            owner      = project.get("owner", "—")
            sponsor    = project.get("sponsor", "")
            target     = project.get("target_date", "")
            dept       = project.get("department", "")
            team       = project.get("team_members", [])
            desc       = project.get("description", "")

            # Due date label
            days = days_until(target) if target else None
            if days is not None:
                if days < 0:
                    due_html = f'<span class="overdue-warn">⚠ {abs(days)}d overdue</span>'
                elif days <= 7:
                    due_html = f'<span class="due-soon">⏳ Due in {days}d</span>'
                else:
                    due_html = f'<span class="on-time">📅 {target}</span>'
            else:
                due_html = f'<span style="font-size:11px;color:#aaa">📅 {target or "—"}</span>'

            with st.expander(f"{'🔴 ' if status=='Off Track' else ''}{project['name']}", expanded=False):
                st.markdown(f"""
                <div style="margin-bottom:8px">
                  <span class="status-pill" style="background:{s_color}">
                    {s_icon} {status}
                  </span>
                  <span style="font-size:11px;color:#999;margin-left:8px">{dept}</span>
                </div>
                <p style="margin:4px 0;font-size:12px"><b>Owner:</b> {owner}</p>
                {"<p style='margin:3px 0;font-size:12px'><b>Sponsor:</b> " + sponsor + "</p>" if sponsor else ""}
                <p style="margin:3px 0">{due_html}</p>
                {"<p style='margin:6px 0 2px;font-size:11px;color:#666'>" + desc[:140] + ("…" if len(desc) > 140 else "") + "</p>" if desc else ""}
                {"<p style='margin:4px 0;font-size:11px;color:#888'>👥 " + ", ".join(team[:3]) + ("…" if len(team) > 3 else "") + "</p>" if team else ""}
                """, unsafe_allow_html=True)

                st.markdown("---")

                # Move to next phase (quick action)
                if phase != "Completed":
                    next_ph = get_next_phase(phase)
                    if st.button(f"→ Move to {next_ph}", key=f"next_{pid}", use_container_width=True):
                        for p in st.session_state.projects:
                            if p["id"] == pid:
                                p["phase"] = next_ph
                                if next_ph == "Completed":
                                    p["status"] = "Completed"
                                break
                        save_projects(st.session_state.projects)
                        st.rerun()

                # Move to any phase
                new_phase = st.selectbox(
                    "Move to any phase",
                    PHASES,
                    index=PHASES.index(phase),
                    key=f"moveto_{pid}",
                )
                if new_phase != phase:
                    if st.button("Apply", key=f"apply_{pid}", use_container_width=True):
                        for p in st.session_state.projects:
                            if p["id"] == pid:
                                p["phase"] = new_phase
                                break
                        save_projects(st.session_state.projects)
                        st.rerun()

                # Update status
                new_status = st.selectbox(
                    "Update status",
                    STATUS_OPTIONS,
                    index=STATUS_OPTIONS.index(status) if status in STATUS_OPTIONS else 0,
                    key=f"stat_{pid}",
                )
                if new_status != status:
                    if st.button("Save Status", key=f"save_stat_{pid}", use_container_width=True):
                        for p in st.session_state.projects:
                            if p["id"] == pid:
                                p["status"] = new_status
                                break
                        save_projects(st.session_state.projects)
                        st.rerun()

                st.markdown("---")

                # Delete (with confirmation)
                if st.session_state.confirm_delete == pid:
                    st.warning("Delete this project?")
                    d1, d2 = st.columns(2)
                    if d1.button("Yes", key=f"del_yes_{pid}", type="primary"):
                        st.session_state.projects = [
                            p for p in st.session_state.projects if p["id"] != pid
                        ]
                        save_projects(st.session_state.projects)
                        st.session_state.confirm_delete = None
                        st.rerun()
                    if d2.button("No", key=f"del_no_{pid}"):
                        st.session_state.confirm_delete = None
                        st.rerun()
                else:
                    if st.button("🗑 Delete", key=f"del_{pid}", use_container_width=True):
                        st.session_state.confirm_delete = pid
                        st.rerun()


# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#aaa;font-size:11px;margin-top:8px'>"
    "UNMC Project Hub · HR Employee Relations · "
    f"Data stored in <code>data/projects.json</code> · "
    f"{total} project(s) loaded"
    "</p>",
    unsafe_allow_html=True,
)
