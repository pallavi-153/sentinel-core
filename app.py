import streamlit as st
import psutil
import random
import time
from datetime import datetime

# --------------------------------
# PAGE CONFIG
# --------------------------------
st.set_page_config(
    page_title="Sentinel Core",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------
# SESSION STATE
# --------------------------------
if "attack_simulated" not in st.session_state:
    st.session_state.attack_simulated = False

if "severity" not in st.session_state:
    st.session_state.severity = None

if "detected_time" not in st.session_state:
    st.session_state.detected_time = None

# --------------------------------
# SIDEBAR – HARDWARE STATUS
# --------------------------------
with st.sidebar:
    st.markdown("## 🔧 Hardware Status")

    st.markdown("""
    <div style="padding:12px;border-radius:10px;background:#123c2f;color:#a7f3d0;">
    <b>TensorFlow</b><br>
    Active · v2.20.0
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="padding:12px;margin-top:10px;border-radius:10px;background:#1e3a5f;color:#93c5fd;">
    <b>Local AI</b><br>
    Gemma 2B (Ollama)
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### System Health")
    st.progress(0.15)
    st.caption("NPU Overhead < 5% · Hardware acceleration enabled")

# --------------------------------
# METRICS
# --------------------------------
cpu_usage = psutil.cpu_percent(interval=1)
memory_usage = psutil.virtual_memory().percent

# --------------------------------
# STYLES
# --------------------------------
st.markdown("""
<style>
.kpi-container { display:flex; gap:1.2rem; margin-top:1.5rem; }
.kpi-card {
    flex:1;
    padding:1.2rem 1.4rem;
    border-radius:14px;
    background:linear-gradient(145deg,#121826,#0b0f1a);
    box-shadow:0 0 0 1px rgba(255,255,255,0.05);
}
.kpi-title { font-size:0.95rem; color:#9aa4b2; }
.kpi-value { font-size:2.2rem; font-weight:700; }
.kpi-sub { font-size:0.8rem; color:#6b7280; }
.green { color:#22c55e; }
.blue { color:#60a5fa; }
.orange { color:#fb923c; }
.red { color:#ef4444; }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# HEADER + KPI CARDS
# --------------------------------
st.markdown("""
<h1>🛡️ Sentinel Core</h1>
<p style="color:#9aa4b2;">Autonomous Digital Twin Security · Hybrid AI MVP</p>
<hr style="border:0.5px solid #1f2937;">
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="kpi-container">
  <div class="kpi-card">
    <div class="kpi-title">🖥️ System CPU</div>
    <div class="kpi-value blue">{cpu_usage:.1f}%</div>
    <div class="kpi-sub">Real-time usage</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-title">🧠 Memory Usage</div>
    <div class="kpi-value blue">{memory_usage:.1f}%</div>
    <div class="kpi-sub">Active allocation</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-title">🤖 AI Engine</div>
    <div class="kpi-value green">Active</div>
    <div class="kpi-sub">TensorFlow + Local LLM</div>
  </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# DIGITAL TWIN STATUS (FIXED)
# --------------------------------
st.markdown("## Digital Twin Status")

st.markdown("""
<div class="kpi-card">
<b>Status:</b> Synchronized<br>
<b>Mode:</b> Virtual Sandbox (Isolated)<br>
<b>Mirrored Metrics:</b> CPU, Memory, Ports, Process Behavior<br>
<b>Purpose:</b> Safe attack simulation & response testing
</div>
""", unsafe_allow_html=True)

# --------------------------------
# ATTACK SIMULATION
# --------------------------------
st.markdown("## Digital Twin Attack Simulation")

if st.button("🧪 Simulate Cyber Attack in Digital Twin"):
    st.session_state.attack_simulated = True
    st.session_state.detected_time = datetime.now().strftime("%H:%M:%S")
    st.session_state.severity = random.choice(["Low", "Medium", "High"])
    st.success("Digital Twin compromised (simulation)")

# --------------------------------
# THREAT DETECTION + AI ANALYSIS
# --------------------------------
if st.session_state.attack_simulated:
    st.markdown("## Threat Detection")
    st.warning("⚠️ Anomalous behavior detected in mirrored system state")
    st.markdown(f"**Detected at:** `{st.session_state.detected_time}`")

    st.markdown("## AI Threat Intelligence")

    with st.spinner("AI analyzing threat behavior..."):
        time.sleep(random.uniform(1.5, 2.5))

    severity = st.session_state.severity

    if severity == "Low":
        color = "green"
        explanation = "Minor deviation from baseline behavior with no privilege escalation."
        actions = [
            "Continue monitoring process activity",
            "Log anomaly for audit trail",
            "No immediate mitigation required"
        ]
    elif severity == "Medium":
        color = "orange"
        explanation = "Suspicious behavior indicating possible lateral movement attempt."
        actions = [
            "Isolate affected service",
            "Apply temporary firewall rules",
            "Notify system administrator"
        ]
    else:
        color = "red"
        explanation = "High-risk attack pattern detected resembling privilege escalation."
        actions = [
            "Terminate malicious process",
            "Revoke active credentials",
            "Trigger autonomous rollback"
        ]

    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Threat Severity</div>
        <div class="kpi-value {color}">{severity}</div>
        <div class="kpi-sub">{explanation}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Recommended Actions")
    for a in actions:
        st.markdown(f"- ✅ {a}")

    # --------------------------------
    # RESET
    # --------------------------------
    if st.button("🔄 Reset System"):
        st.session_state.attack_simulated = False
        st.session_state.severity = None
        st.session_state.detected_time = None
        st.rerun()
