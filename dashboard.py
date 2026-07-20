import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="AI Agent Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=Nunito:wght@400;600;700;800&display=swap');
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
[data-testid="stToolbar"] {visibility: hidden;}
[data-testid="stDecoration"] {display: none;}
[data-testid="stStatusWidget"] {visibility: hidden;}
html, body, .stApp { font-family: 'Nunito', sans-serif; background-color: #050d1f; }
.stApp {
    background-image: url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1600&q=85');
    background-size: cover; background-position: center;
    background-attachment: fixed; background-repeat: no-repeat;
}
.stApp::before {
    content: ''; position: fixed; inset: 0;
    background: linear-gradient(135deg,rgba(5,13,31,0.90) 0%,rgba(8,30,90,0.82) 50%,rgba(6,80,160,0.75) 100%);
    z-index: 0; pointer-events: none;
}
[data-testid="stSidebar"] {
    background: rgba(4,10,35,0.80) !important;
    backdrop-filter: blur(20px) !important;
    border-right: 1px solid rgba(56,189,248,0.12) !important;
}
[data-testid="stSidebar"] * { color: rgba(255,255,255,0.85) !important; }
[data-testid="stSidebar"] .stButton button {
    background: rgba(56,189,248,0.10) !important;
    border: 1px solid rgba(56,189,248,0.25) !important;
    color: #38bdf8 !important; border-radius: 10px !important;
    font-weight: 700 !important; font-size: 12px !important; transition: all 0.25s !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(56,189,248,0.20) !important; transform: translateX(3px) !important;
}
.block-container { padding-top: 1.4rem !important; padding-bottom: 2rem !important; position: relative; z-index: 1; }
.stButton button {
    background: linear-gradient(135deg, #0a74da 0%, #06b6d4 100%) !important;
    color: white !important; border: none !important; border-radius: 12px !important;
    font-weight: 800 !important; font-family: 'Poppins', sans-serif !important;
    font-size: 13px !important; padding: 0.55rem 1.2rem !important;
    transition: all 0.25s ease !important; letter-spacing: 0.3px !important;
}
.stButton button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 25px rgba(6,182,212,0.35) !important; }
.stButton button:active { transform: translateY(0) !important; }
.stTextInput input, .stTextArea textarea {
    background: rgba(10,20,60,0.80) !important; color: #ffffff !important;
    border: 1px solid rgba(56,189,248,0.30) !important; border-radius: 10px !important;
    font-family: 'Nunito', sans-serif !important; font-size: 13px !important; caret-color: #38bdf8 !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder { color: rgba(255,255,255,0.32) !important; }
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: rgba(56,189,248,0.65) !important;
    box-shadow: 0 0 0 3px rgba(56,189,248,0.12) !important;
    background: rgba(10,20,60,0.95) !important;
}
.stTextInput label, .stTextArea label, .stSelectbox label {
    color: rgba(255,255,255,0.65) !important; font-size: 11px !important;
    font-weight: 700 !important; letter-spacing: 0.8px !important; text-transform: uppercase !important;
}
[data-baseweb="select"] > div {
    background: rgba(10,20,60,0.80) !important;
    border: 1px solid rgba(56,189,248,0.30) !important;
    border-radius: 10px !important; color: white !important;
}
[data-baseweb="select"] span, [data-baseweb="select"] div { color: white !important; }
[data-baseweb="menu"] { background: rgba(10,20,60,0.97) !important; }
[data-baseweb="option"] { background: transparent !important; color: white !important; }
[data-baseweb="option"]:hover { background: rgba(56,189,248,0.15) !important; }
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.04) !important; border-radius: 14px !important;
    padding: 5px !important; gap: 4px !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    backdrop-filter: blur(10px) !important; flex-wrap: wrap !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important; color: rgba(255,255,255,0.45) !important;
    border-radius: 10px !important; font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important; font-size: 12px !important; padding: 7px 14px !important;
}
.stTabs [aria-selected="true"] { background: linear-gradient(135deg, #0a74da, #06b6d4) !important; color: white !important; }
.stTabs [data-baseweb="tab-highlight"] { display: none !important; }
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(56,189,248,0.15) !important;
    border-radius: 10px !important; color: white !important; font-weight: 700 !important;
}
.streamlit-expanderContent {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(56,189,248,0.10) !important;
    border-top: none !important; color: rgba(255,255,255,0.80) !important;
}
[data-testid="stAlert"] {
    background: rgba(10,20,60,0.75) !important; border-radius: 10px !important;
    border: 1px solid rgba(56,189,248,0.20) !important;
}
[data-testid="stAlert"] p { color: white !important; }
p, li { color: rgba(255,255,255,0.82); }
.stMarkdown p { color: rgba(255,255,255,0.82) !important; }
.stSpinner > div { border-top-color: #38bdf8 !important; }
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: rgba(255,255,255,0.02); }
::-webkit-scrollbar-thumb { background: rgba(56,189,248,0.28); border-radius: 3px; }
.stCode, code { background: rgba(10,20,60,0.90) !important; color: #38bdf8 !important; }
[data-testid="collapsedControl"] {display: none !important;}
section[data-testid="stSidebar"] {min-width: 280px !important; max-width: 280px !important;}
[data-testid="collapsedControl"] svg,
button[aria-label="Toggle sidebar"],
button[aria-label="Collapse sidebar"],
button[aria-label="Expand sidebar"],
button[title="Collapse sidebar"],
button[title="Expand sidebar"] {display: none !important;}
section[data-testid="stSidebar"] {
    min-width: 280px !important;
    max-width: 280px !important;
    transform: none !important;
}
</style>
""", unsafe_allow_html=True)

def get_headers():
    return {"x-api-key": st.session_state.get("api_key", "")}

def result_box(text, color="#38bdf8"):
    safe = str(text).replace("<","&lt;").replace(">","&gt;")
    st.markdown(f"""<div style="background:rgba(56,189,248,0.05);
        border:1px solid rgba(56,189,248,0.18);border-left:4px solid {color};
        border-radius:12px;padding:16px 18px;color:rgba(255,255,255,0.85);
        font-size:13px;line-height:1.80;white-space:pre-wrap;word-wrap:break-word;
        margin-top:12px;font-family:'Nunito',sans-serif;">{safe}</div>""",
        unsafe_allow_html=True)

def section_header(icon, title, subtitle=""):
    st.markdown(f"""<div style="margin-bottom:18px;">
        <div style="font-family:'Poppins',sans-serif;font-size:20px;font-weight:700;
                    color:white;display:flex;align-items:center;gap:10px;">
            <span style="font-size:22px;">{icon}</span>{title}</div>
        <div style="color:rgba(255,255,255,0.42);font-size:12px;margin-top:4px;margin-left:32px;">
            {subtitle}</div></div>""", unsafe_allow_html=True)

def stat_card(icon, number, label, gradient):
    st.markdown(f"""<div style="background:rgba(255,255,255,0.055);backdrop-filter:blur(14px);
        border:1px solid rgba(255,255,255,0.10);border-radius:14px;
        padding:14px 16px;position:relative;overflow:hidden;height:90px;">
        <div style="position:absolute;top:0;left:0;right:0;height:3px;background:{gradient};"></div>
        <div style="font-size:22px;position:absolute;right:14px;bottom:10px;opacity:0.16;">{icon}</div>
        <div style="font-family:'Poppins',sans-serif;font-size:26px;font-weight:800;color:white;margin-top:6px;">
            {number}</div>
        <div style="font-size:10px;color:rgba(255,255,255,0.42);font-weight:700;
                    letter-spacing:0.5px;text-transform:uppercase;">{label}</div></div>""",
        unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""<div style="text-align:center;padding:10px 0 18px;">
        <div style="width:52px;height:52px;background:linear-gradient(135deg,#0a74da,#06b6d4);
                    border-radius:14px;display:flex;align-items:center;justify-content:center;
                    font-size:26px;margin:0 auto 10px;">🤖</div>
        <div style="font-family:'Poppins',sans-serif;font-size:15px;font-weight:800;color:white;">
            AI Agent Platform</div>
        <div style="font-size:10px;color:rgba(255,255,255,0.30);margin-top:2px;">
            v3.0 · Groq + CrewAI</div></div>
    <div style="height:1px;background:linear-gradient(90deg,transparent,rgba(56,189,248,0.30),transparent);
                margin:0 0 16px;"></div>""", unsafe_allow_html=True)

    st.markdown('<div style="font-size:10px;color:rgba(255,255,255,0.35);font-weight:700;letter-spacing:1.2px;text-transform:uppercase;margin-bottom:6px;">🔑 API Key</div>', unsafe_allow_html=True)
    api_input = st.text_input("API Key", placeholder="Paste your client API key", label_visibility="collapsed")
    if api_input:
        st.session_state["api_key"] = api_input
    if st.session_state.get("api_key"):
        st.markdown('<div style="background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.25);border-radius:8px;padding:6px 10px;font-size:11px;color:#34d399;font-weight:700;margin-top:6px;text-align:center;">✓ Key Connected</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:10px;color:rgba(255,255,255,0.35);font-weight:700;letter-spacing:1.2px;text-transform:uppercase;margin-bottom:8px;">➕ Register Client</div>', unsafe_allow_html=True)
    new_name = st.text_input("Client name", placeholder="e.g. Company A", label_visibility="collapsed", key="reg_name")
    if st.button("Register New Client", use_container_width=True):
        if not new_name:
            st.warning("Enter client name!")
        else:
            try:
                r = requests.post(f"{API_URL}/clients/register", json={"name": new_name})
                data = r.json()
                st.success("Registered!")
                key_val = data.get("api_key","")
                st.markdown(f'''<div style="background:rgba(56,189,248,0.12);border:1px solid rgba(56,189,248,0.4);border-radius:8px;padding:10px 12px;font-family:monospace;font-size:12px;color:#38bdf8;word-break:break-all;margin-top:6px;">{key_val}</div><div style="color:rgba(255,255,255,0.5);font-size:10px;margin-top:4px;">⚠️ Copy this key — shown only once!</div>''', unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Error: {e}")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:10px;color:rgba(255,255,255,0.35);font-weight:700;letter-spacing:1.2px;text-transform:uppercase;margin-bottom:8px;">📋 My History</div>', unsafe_allow_html=True)
    if st.button("🔄 Load History", use_container_width=True):
        if not st.session_state.get("api_key"):
            st.warning("Enter API key first!")
        else:
            try:
                r = requests.get(f"{API_URL}/history", headers=get_headers())
                history = r.json()
                if not history:
                    st.info("No results yet!")
                else:
                    for item in history[:6]:
                        with st.expander(f"📌 {item['topic'][:26]}"):
                            st.caption(item['created_at'])
                            st.write(item["result"][:250]+"...")
            except Exception as e:
                st.error(f"Error: {e}")

    st.markdown('<div style="margin-top:20px;padding-top:14px;border-top:1px solid rgba(255,255,255,0.07);text-align:center;font-size:9px;color:rgba(255,255,255,0.18);">AI Agent Platform v3.0<br>CrewAI · FastAPI · ChromaDB · Groq</div>', unsafe_allow_html=True)

# ── Header + Stats ────────────────────────────────────────────────────────────
st.markdown("""<style>@keyframes pulse{0%,100%{opacity:1}50%{opacity:0.3}}</style>
<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:20px;">
    <div>
        <div style="font-family:'Poppins',sans-serif;font-size:26px;font-weight:800;color:white;line-height:1.1;">
            AI Agent Platform</div>
        <div style="font-size:12px;color:rgba(255,255,255,0.38);margin-top:4px;">
            Intelligent automation · research · content · marketing · publishing · support</div></div>
    <div style="background:rgba(16,185,129,0.15);border:1px solid rgba(16,185,129,0.30);
                border-radius:20px;padding:6px 16px;font-size:11px;font-weight:800;
                color:#34d399;display:flex;align-items:center;gap:6px;">
        <span style="width:7px;height:7px;border-radius:50%;background:#34d399;display:inline-block;
                     animation:pulse 1.5s infinite;"></span>Platform Live</div></div>""",
    unsafe_allow_html=True)

try:
    mon = requests.get(f"{API_URL}/monitoring", timeout=2).json()
    total_runs=mon.get("total_runs",0); today_runs=mon.get("today_runs",0)
    total_clients=mon.get("total_clients",0); total_agents=mon.get("total_agents",8)
except:
    total_runs=today_runs=total_clients=total_agents="—"

c1,c2,c3,c4 = st.columns(4)
with c1: stat_card("🤖",total_runs,"Total Agent Runs","linear-gradient(90deg,#0a74da,#06b6d4)")
with c2: stat_card("📅",today_runs,"Runs Today","linear-gradient(90deg,#8b5cf6,#06b6d4)")
with c3: stat_card("👥",total_clients,"Active Clients","linear-gradient(90deg,#10b981,#06b6d4)")
with c4: stat_card("⚡",total_agents,"Agents Available","linear-gradient(90deg,#f59e0b,#ef4444)")

st.markdown("<br>", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tabs = st.tabs(["🔍  Research","📝  3-Agent Pipeline","🚀  Full 6-Agent Pipeline",
                "🧠  Knowledge Base","📣  Marketing","🎯  More Agents",
                "⚙️  Configuration","📊  Monitoring"])

# ─── TAB 1: RESEARCH ────────────────────────────────────────────────────────
with tabs[0]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("🔍","Research Agent","Searches the web in real-time and delivers sharp, accurate insights on any topic")
    col_l,col_r = st.columns([3,2])
    with col_l:
        topic1 = st.text_input("Topic to Research", placeholder="e.g. quantum computing, blockchain, climate change", key="t1")
        if st.button("🚀 Run Research Agent", key="b1", use_container_width=True):
            if not st.session_state.get("api_key"): st.warning("⚠️ Enter your API key in the sidebar!")
            elif not topic1: st.warning("⚠️ Enter a topic!")
            else:
                with st.spinner("🤖 Agent is searching the web..."):
                    try:
                        r = requests.post(f"{API_URL}/run-research-agent", json={"topic":topic1}, headers=get_headers())
                        data = r.json()
                        st.success("✅ Research Complete!")
                        result_box(data.get("result",str(data)))
                    except Exception as e: st.error(f"❌ Error: {e}")
    with col_r:
        for cap in [("🌐","Real-time web search — DuckDuckGo"),("📋","Extracts 5 key facts & keywords"),
                    ("💾","Auto-saved to your history"),("⚡","Results in ~30 seconds"),("🔒","Isolated per client")]:
            st.markdown(f'<div style="display:flex;align-items:center;gap:10px;padding:7px 0;border-bottom:1px solid rgba(255,255,255,0.05);font-size:12px;color:rgba(255,255,255,0.65);"><span style="font-size:15px;">{cap[0]}</span>{cap[1]}</div>', unsafe_allow_html=True)

# ─── TAB 2: 3-AGENT PIPELINE ────────────────────────────────────────────────
with tabs[1]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("📝","3-Agent Content Pipeline","Research → Write → SEO Optimize — produces a full blog post")
    st.markdown("""<div style="display:flex;align-items:center;justify-content:center;gap:0;margin-bottom:22px;flex-wrap:wrap;">
        <div style="background:rgba(10,116,218,0.2);border:1px solid rgba(10,116,218,0.4);border-radius:10px;padding:10px 16px;text-align:center;"><div style="font-size:18px;">🔍</div><div style="font-size:10px;font-weight:800;color:#38bdf8;">Research Agent</div></div>
        <div style="color:#38bdf8;font-size:18px;padding:0 8px;">→</div>
        <div style="background:rgba(139,92,246,0.2);border:1px solid rgba(139,92,246,0.4);border-radius:10px;padding:10px 16px;text-align:center;"><div style="font-size:18px;">✍️</div><div style="font-size:10px;font-weight:800;color:#a78bfa;">Writer Agent</div></div>
        <div style="color:#38bdf8;font-size:18px;padding:0 8px;">→</div>
        <div style="background:rgba(16,185,129,0.2);border:1px solid rgba(16,185,129,0.4);border-radius:10px;padding:10px 16px;text-align:center;"><div style="font-size:18px;">📈</div><div style="font-size:10px;font-weight:800;color:#34d399;">SEO Agent</div></div>
        <div style="color:#38bdf8;font-size:18px;padding:0 8px;">→</div>
        <div style="background:rgba(245,158,11,0.2);border:1px solid rgba(245,158,11,0.4);border-radius:10px;padding:10px 16px;text-align:center;"><div style="font-size:18px;">📄</div><div style="font-size:10px;font-weight:800;color:#fbbf24;">Final Post</div></div>
    </div>""", unsafe_allow_html=True)
    topic2 = st.text_input("Blog Topic", placeholder="e.g. future of artificial intelligence, electric vehicles", key="t2")
    if st.button("🚀 Generate Blog Post (3 Agents)", key="b2", use_container_width=True):
        if not st.session_state.get("api_key"): st.warning("⚠️ Enter your API key in the sidebar!")
        elif not topic2: st.warning("⚠️ Enter a topic!")
        else:
            with st.spinner("🤖🤖🤖 3 agents collaborating... (~2-3 mins)"):
                try:
                    r = requests.post(f"{API_URL}/run-content-pipeline", json={"topic":topic2}, headers=get_headers())
                    data = r.json()
                    st.success("✅ Blog Post Generated!")
                    result_box(data.get("result",str(data)))
                except Exception as e: st.error(f"❌ Error: {e}")

# ─── TAB 3: FULL 6-AGENT PIPELINE ───────────────────────────────────────────
with tabs[2]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("🚀","Full 6-Agent Pipeline","Complete document-specified workflow — Research→Strategy→Write→Edit→SEO→Publish")
    stages=[("#38bdf8","1","🔍 Research","Web facts & keywords"),("#a78bfa","2","📊 Strategy","Content outline"),
            ("#34d399","3","✍️ Writer","Full blog post"),("#fbbf24","4","✏️ Editor","Polish & improve"),
            ("#f472b6","5","📈 SEO","Google optimize"),("#fb923c","6","📤 Publisher","CMS + email")]
    cols = st.columns(6)
    for col,(color,num,label,desc) in zip(cols,stages):
        with col:
            st.markdown(f'<div style="background:rgba(255,255,255,0.05);border:1px solid {color}44;border-radius:12px;padding:10px 8px;text-align:center;"><div style="width:24px;height:24px;border-radius:50%;background:{color};display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:800;color:#050d1f;margin:0 auto 6px;">{num}</div><div style="font-size:10px;font-weight:800;color:{color};line-height:1.3;">{label}</div><div style="font-size:9px;color:rgba(255,255,255,0.38);margin-top:4px;">{desc}</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div style="background:rgba(251,146,60,0.08);border:1px solid rgba(251,146,60,0.25);border-radius:10px;padding:12px 14px;margin-bottom:14px;"><div style="font-size:12px;color:#fb923c;font-weight:700;">⏱️ Expected time: 5-8 minutes</div><div style="font-size:11px;color:rgba(255,255,255,0.50);margin-top:3px;">6 agents run sequentially. Publishing to dev.to automatically!</div></div>', unsafe_allow_html=True)
    topic3 = st.text_input("Content Topic", placeholder="e.g. The Future of AI in Healthcare, Sustainable Energy Trends", key="t3")
    if st.button("🚀 Run Full 6-Agent Pipeline", key="b3", use_container_width=True):
        if not st.session_state.get("api_key"): st.warning("⚠️ Enter your API key in the sidebar!")
        elif not topic3: st.warning("⚠️ Enter a topic!")
        else:
            with st.spinner("🤖🤖🤖🤖🤖🤖 All 6 agents running... (5-8 mins)"):
                try:
                    r = requests.post(f"{API_URL}/run-full-pipeline", json={"topic":topic3}, headers=get_headers(), timeout=600)
                    data = r.json()
                    st.success("✅ Full Pipeline Complete! (6 agents ran)")
                    result_box(data.get("content", data.get("result", str(data))), color="#fb923c")
                    pub = data.get("publish_result", {})
                    if pub.get("success"):
                        st.markdown(f'<div style="background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.3);border-radius:10px;padding:12px;margin-top:10px;font-size:12px;color:#34d399;font-weight:700;">🌐 Published live! <a href="{pub.get("post_url","")}" target="_blank" style="color:#38bdf8;">View post →</a></div>', unsafe_allow_html=True)
                except Exception as e: st.error(f"❌ Error: {e}")

# ─── TAB 4: KNOWLEDGE BASE ───────────────────────────────────────────────────
with tabs[3]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("🧠","Knowledge Base","Upload company documents — agents use your data to answer questions accurately")
    col_up,col_ask = st.columns(2)
    with col_up:
        st.markdown('<div style="background:rgba(255,255,255,0.055);backdrop-filter:blur(18px);border:1px solid rgba(56,189,248,0.14);border-radius:16px;padding:20px;"><div style="font-family:\'Poppins\',sans-serif;font-size:13px;font-weight:700;color:#38bdf8;margin-bottom:14px;">📤 Upload Document</div>', unsafe_allow_html=True)
        doc_id=st.text_input("Document ID",placeholder="e.g. company_info, product_catalog",key="did")
        doc_text=st.text_area("Document Content",placeholder="Paste your company info, product details, FAQs, guidelines, pricing...",height=160,key="dtxt")
        if st.button("📤 Upload to Knowledge Base",key="bup",use_container_width=True):
            if not st.session_state.get("api_key"): st.warning("⚠️ Enter API key!")
            elif not doc_id or not doc_text: st.warning("⚠️ Fill in both fields!")
            else:
                try:
                    r=requests.post(f"{API_URL}/knowledge/upload",json={"doc_id":doc_id,"text":doc_text},headers=get_headers())
                    st.success(f"✅ {r.json().get('message','Uploaded!')}")
                except Exception as e: st.error(f"❌ Error: {e}")
        st.markdown("</div>", unsafe_allow_html=True)
    with col_ask:
        st.markdown('<div style="background:rgba(255,255,255,0.055);backdrop-filter:blur(18px);border:1px solid rgba(56,189,248,0.14);border-radius:16px;padding:20px;"><div style="font-family:\'Poppins\',sans-serif;font-size:13px;font-weight:700;color:#38bdf8;margin-bottom:14px;">💬 Ask Your Documents</div>', unsafe_allow_html=True)
        question=st.text_input("Your Question",placeholder="What is our product price? Who is our CEO?",key="kq")
        if st.button("🧠 Ask Knowledge Agent",key="bask",use_container_width=True):
            if not st.session_state.get("api_key"): st.warning("⚠️ Enter API key!")
            elif not question: st.warning("⚠️ Enter a question!")
            else:
                with st.spinner("🧠 Searching your knowledge base..."):
                    try:
                        r=requests.post(f"{API_URL}/ask-knowledge-agent",json={"topic":question},headers=get_headers())
                        data=r.json()
                        st.success("✅ Answer Found!")
                        result_box(data.get("answer",str(data)))
                    except Exception as e: st.error(f"❌ Error: {e}")
        st.markdown('<div style="margin-top:16px;padding:12px;background:rgba(56,189,248,0.06);border:1px solid rgba(56,189,248,0.15);border-radius:10px;"><div style="font-size:10px;color:rgba(255,255,255,0.45);font-weight:700;text-transform:uppercase;letter-spacing:0.8px;margin-bottom:5px;">💡 How it works</div><div style="font-size:11px;color:rgba(255,255,255,0.50);line-height:1.7;">Upload text → ChromaDB vector store → agent retrieves relevant context → answers using YOUR data only</div></div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ─── TAB 5: MARKETING ────────────────────────────────────────────────────────
with tabs[4]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("📣","Marketing Agent","Generate complete campaign-ready marketing material for any product or service")
    col_ml,col_mr = st.columns([3,2])
    with col_ml:
        topic4=st.text_input("Product / Service / Brand",placeholder="e.g. AI productivity app, eco-friendly shoes, mobile banking",key="t4")
        if st.button("🚀 Generate Marketing Campaign",key="b4",use_container_width=True):
            if not st.session_state.get("api_key"): st.warning("⚠️ Enter API key in sidebar!")
            elif not topic4: st.warning("⚠️ Enter a product or topic!")
            else:
                with st.spinner("📣 Creating your marketing campaign..."):
                    try:
                        r=requests.post(f"{API_URL}/run-marketing-agent",json={"topic":topic4},headers=get_headers())
                        data=r.json()
                        st.success("✅ Campaign Created!")
                        result_box(data.get("result",str(data)),color="#f472b6")
                    except Exception as e: st.error(f"❌ Error: {e}")
    with col_mr:
        for item in [("🏷️","Catchy tagline"),("🎯","Target audience"),("📱","3 social media posts"),("📧","3 email subject lines"),("📊","Campaign strategy overview")]:
            st.markdown(f'<div style="display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid rgba(255,255,255,0.05);font-size:12px;color:rgba(255,255,255,0.65);"><span style="font-size:16px;">{item[0]}</span>{item[1]}</div>', unsafe_allow_html=True)

# ─── TAB 6: MORE AGENTS ──────────────────────────────────────────────────────
with tabs[5]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("🎯","More Agents","Customer support · Business strategy · Content editor")
    AGENTS={"🤝 Customer Support":{"endpoint":"/run-support-agent","placeholder":"e.g. My order hasn't arrived after 7 days. What should I do?","desc":"Professional & empathetic responses","color":"#34d399"},
            "📊 Strategy":{"endpoint":"/run-strategy-agent","placeholder":"e.g. Launch a SaaS product for small businesses in India","desc":"Full strategy with goals, risks & actions","color":"#a78bfa"},
            "✏️ Editor":{"endpoint":"/run-editor-agent","placeholder":"Paste the content you want improved here...","desc":"Polishes content for clarity & impact","color":"#fbbf24"}}
    if "selected_agent" not in st.session_state:
        st.session_state["selected_agent"] = list(AGENTS.keys())[0]
    sc1,sc2,sc3 = st.columns(3)
    for col,name in zip([sc1,sc2,sc3],AGENTS.keys()):
        info=AGENTS[name]; is_sel=st.session_state["selected_agent"]==name
        border=f"2px solid {info['color']}" if is_sel else "1px solid rgba(255,255,255,0.10)"
        bg="rgba(56,189,248,0.08)" if is_sel else "rgba(255,255,255,0.04)"
        with col:
            st.markdown(f'<div style="background:{bg};backdrop-filter:blur(14px);border:{border};border-radius:14px;padding:16px;text-align:center;margin-bottom:10px;"><div style="font-size:24px;margin-bottom:6px;">{name.split()[0]}</div><div style="font-size:11px;font-weight:800;color:white;">{" ".join(name.split()[1:])}</div><div style="font-size:10px;color:rgba(255,255,255,0.38);margin-top:4px;">{info["desc"]}</div></div>', unsafe_allow_html=True)
            if st.button("Select",key=f"sel_{name}",use_container_width=True):
                st.session_state["selected_agent"]=name; st.rerun()
    selected=st.session_state["selected_agent"]; info=AGENTS[selected]
    st.markdown(f'<div style="background:rgba(255,255,255,0.055);backdrop-filter:blur(18px);border:1px solid rgba(56,189,248,0.14);border-radius:16px;padding:20px;margin-top:4px;"><div style="font-family:\'Poppins\',sans-serif;font-size:13px;font-weight:700;color:{info["color"]};margin-bottom:14px;">{selected}</div>', unsafe_allow_html=True)
    input5=st.text_area("Input",placeholder=info["placeholder"],height=130,key="t5")
    if st.button("🚀 Run Agent",key="b5",use_container_width=True):
        if not st.session_state.get("api_key"): st.warning("⚠️ Enter API key in sidebar!")
        elif not input5: st.warning("⚠️ Enter some input!")
        else:
            with st.spinner(f"🤖 {selected} is working..."):
                try:
                    r=requests.post(f"{API_URL}{info['endpoint']}",json={"topic":input5},headers=get_headers())
                    data=r.json(); st.success("✅ Done!")
                    result_box(data.get("result",str(data)),color=info["color"])
                except Exception as e: st.error(f"❌ Error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

# ─── TAB 7: CONFIGURATION PANEL ─────────────────────────────────────────────
with tabs[6]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("⚙️","Agent Configuration Panel","Create and run fully custom agents — define role, goal and backstory yourself")
    st.markdown('<div style="background:rgba(56,189,248,0.06);border:1px solid rgba(56,189,248,0.18);border-radius:10px;padding:12px 14px;margin-bottom:18px;"><div style="font-size:12px;color:#38bdf8;font-weight:700;">📌 What is this?</div><div style="font-size:11px;color:rgba(255,255,255,0.55);margin-top:4px;line-height:1.6;">This is the Configuration Panel from the platform architecture document. Define any custom AI agent with its own role, goal and personality — without writing any code.</div></div>', unsafe_allow_html=True)

    col_cfg1, col_cfg2 = st.columns(2)
    with col_cfg1:
        cfg_name = st.text_input("Agent Name", placeholder="e.g. Legal Research Agent", key="cfg_name")
        cfg_role = st.text_input("Agent Role", placeholder="e.g. Senior Legal Researcher", key="cfg_role")
    with col_cfg2:
        cfg_goal = st.text_input("Agent Goal", placeholder="e.g. Research and summarize legal regulations about data privacy", key="cfg_goal")
        cfg_back = st.text_input("Backstory", placeholder="e.g. Expert lawyer with 15 years experience in tech law", key="cfg_back")

    task_input = st.text_input(
        "What should this agent do?",
        placeholder="e.g. Research Indian data privacy laws and summarize the top 5 key points with penalties",
        key="task_input"
    )

    if st.button("⚙️ Create & Run Custom Agent", key="bcfg", use_container_width=True):
        if not st.session_state.get("api_key"):
            st.warning("⚠️ Enter API key in sidebar!")
        elif not all([cfg_name, cfg_role, cfg_goal, cfg_back, task_input]):
            st.warning("⚠️ Fill in all 5 fields!")
        else:
            with st.spinner(f"⚙️ Running custom agent: {cfg_name}..."):
                try:
                    r = requests.post(
                        f"{API_URL}/run-custom-agent",
                        json={
                            "agent_name": cfg_name,
                            "agent_role": cfg_role,
                            "agent_goal": cfg_goal,
                            "backstory": cfg_back,
                            "task": task_input
                        },
                        headers=get_headers()
                    )
                    data = r.json()
                    st.success(f"✅ Custom Agent '{data.get('agent_name', cfg_name)}' ran successfully!")
                    result_box(data.get("result", str(data)), color="#a78bfa")
                except Exception as e:
                    st.error(f"❌ Error: {e}")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div style="font-family:\'Poppins\',sans-serif;font-size:13px;font-weight:700;color:rgba(255,255,255,0.60);margin-bottom:12px;">💡 Example Agent Configurations</div>', unsafe_allow_html=True)
    examples=[("🏥","Medical Research Agent","Senior Medical Researcher","Research and summarize medical studies about diabetes treatment"),
              ("⚖️","Legal Research Agent","Expert Corporate Lawyer","Summarize data privacy regulations in India for a tech startup"),
              ("📈","Financial Analysis Agent","Senior Financial Analyst","Analyze and summarize market trends in the EV sector for 2025")]
    ex_cols=st.columns(3)
    for col,(icon,name,role,goal) in zip(ex_cols,examples):
        with col:
            st.markdown(f'<div style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);border-radius:12px;padding:14px;"><div style="font-size:20px;margin-bottom:6px;">{icon}</div><div style="font-size:12px;font-weight:800;color:white;margin-bottom:4px;">{name}</div><div style="font-size:10px;color:rgba(255,255,255,0.40);margin-bottom:4px;">Role: {role}</div><div style="font-size:10px;color:rgba(255,255,255,0.40);">Goal: {goal[:55]}...</div></div>', unsafe_allow_html=True)

# ─── TAB 8: MONITORING ───────────────────────────────────────────────────────
with tabs[7]:
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("📊","Monitoring Dashboard","Real-time platform usage — agent runs, top topics, client activity")
    if st.button("🔄 Refresh Monitoring Data",key="refresh_mon"):
        try:
            r=requests.get(f"{API_URL}/monitoring"); mon=r.json()
            m1,m2,m3,m4=st.columns(4)
            with m1: stat_card("🤖",mon.get("total_runs",0),"Total Agent Runs","linear-gradient(90deg,#0a74da,#06b6d4)")
            with m2: stat_card("📅",mon.get("today_runs",0),"Runs Today","linear-gradient(90deg,#8b5cf6,#a78bfa)")
            with m3: stat_card("👥",mon.get("total_clients",0),"Total Clients","linear-gradient(90deg,#10b981,#34d399)")
            with m4: stat_card("⚡",mon.get("total_agents",8),"Agents Available","linear-gradient(90deg,#f59e0b,#fb923c)")
            st.markdown("<br>", unsafe_allow_html=True)
            mc1,mc2=st.columns(2)
            with mc1:
                st.markdown('<div style="background:rgba(255,255,255,0.055);backdrop-filter:blur(18px);border:1px solid rgba(56,189,248,0.14);border-radius:16px;padding:18px;"><div style="font-family:\'Poppins\',sans-serif;font-size:13px;font-weight:700;color:#38bdf8;margin-bottom:12px;">🔥 Top Topics</div>', unsafe_allow_html=True)
                topics=mon.get("top_topics",[])
                if topics:
                    for item in topics:
                        st.markdown(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:8px 10px;background:rgba(255,255,255,0.04);border-radius:8px;margin-bottom:6px;"><span style="font-size:12px;color:white;font-weight:600;">{item["topic"][:32]}</span><span style="font-size:11px;font-weight:800;color:#38bdf8;">{item["count"]} runs</span></div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div style="font-size:12px;color:rgba(255,255,255,0.35);padding:10px;">No data yet — run some agents first!</div>', unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
            with mc2:
                st.markdown('<div style="background:rgba(255,255,255,0.055);backdrop-filter:blur(18px);border:1px solid rgba(56,189,248,0.14);border-radius:16px;padding:18px;"><div style="font-family:\'Poppins\',sans-serif;font-size:13px;font-weight:700;color:#a78bfa;margin-bottom:12px;">👥 Client Activity</div>', unsafe_allow_html=True)
                clients=mon.get("client_usage",[])
                if clients:
                    for item in clients:
                        st.markdown(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:8px 10px;background:rgba(255,255,255,0.04);border-radius:8px;margin-bottom:6px;"><span style="font-size:12px;color:white;font-weight:600;">{item["client"]}</span><span style="font-size:11px;font-weight:800;color:#a78bfa;">{item["count"]} runs</span></div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div style="font-size:12px;color:rgba(255,255,255,0.35);padding:10px;">No client activity yet!</div>', unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
        except Exception as e: st.error(f"❌ Could not load monitoring data: {e}")
    else:
        st.markdown('<div style="text-align:center;padding:40px 0;color:rgba(255,255,255,0.28);font-size:13px;">Click <b style="color:#38bdf8;">Refresh Monitoring Data</b> to load live stats</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div style="text-align:center;padding:14px;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.06);border-radius:12px;font-size:11px;color:rgba(255,255,255,0.20);">🤖 AI Agent Platform v3.0 &nbsp;·&nbsp; 8 Agents &nbsp;·&nbsp; 2 Pipelines &nbsp;·&nbsp; CrewAI · FastAPI · ChromaDB · Groq LLaMA 3 · Streamlit</div>', unsafe_allow_html=True)
