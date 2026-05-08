import streamlit as st
import requests
import json
import time
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ─── PAGE CONFIG ───
st.set_page_config(
    page_title="MRAG · Multimodal Agentic RAG",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS ───
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif !important;
    background-color: #060912 !important;
    color: #dde3f5 !important;
}
.stApp {
    background: #060912 !important;
    background-image:
        linear-gradient(rgba(45,122,255,.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(45,122,255,.025) 1px, transparent 1px) !important;
    background-size: 48px 48px !important;
}
[data-testid="stSidebar"] {
    background: #0b0f1e !important;
    border-right: 1px solid #1e2640 !important;
}
[data-testid="stSidebar"] * { color: #dde3f5 !important; }
[data-testid="stSidebarContent"] { padding: 1.5rem 1rem !important; }

.mrag-header {
    display: flex; align-items: center; gap: 14px;
    padding: 0.5rem 0 1.5rem 0;
    border-bottom: 1px solid #1e2640; margin-bottom: 1.5rem;
}
.mrag-logo-mark {
    width: 44px; height: 44px;
    background: linear-gradient(135deg, #2d7aff, #1a4fff);
    border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px;
    box-shadow: 0 0 24px rgba(45,122,255,0.4);
    flex-shrink: 0;
}
.mrag-logo-title { font-size: 24px; font-weight: 800; letter-spacing: -0.5px; color: #dde3f5; }
.mrag-logo-title span { color: #2d7aff; }
.mrag-logo-sub { font-family: 'Space Mono', monospace; font-size: 9px; letter-spacing: 1.5px; text-transform: uppercase; color: #3d4d70; }

.status-badge {
    display: inline-flex; align-items: center; gap: 6px;
    font-family: 'Space Mono', monospace; font-size: 10px; letter-spacing: 0.5px;
    padding: 5px 12px; border-radius: 100px; border: 1px solid #1e2640;
}
.status-badge.online  { border-color: #00e5aa; color: #00e5aa; background: rgba(0,229,170,0.08); }
.status-badge.offline { border-color: #3d4d70; color: #3d4d70; }
.status-badge.error   { border-color: #ff5c7a; color: #ff5c7a; }
.status-dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; display: inline-block; }

.mrag-card {
    background: #0b0f1e; border: 1px solid #1e2640;
    border-radius: 14px; padding: 18px 20px; margin-bottom: 14px;
}
.mrag-card-accent {
    background: #0b0f1e; border: 1px solid #2d7aff;
    border-radius: 14px; padding: 18px 20px; margin-bottom: 14px;
    box-shadow: 0 0 0 1px rgba(45,122,255,0.1), 0 4px 24px rgba(45,122,255,0.08);
}
.card-label {
    font-family: 'Space Mono', monospace; font-size: 9px; letter-spacing: 1.5px;
    text-transform: uppercase; color: #3d4d70; margin-bottom: 10px;
}
.card-label-blue { color: #2d7aff !important; }
.answer-text { font-size: 15px; line-height: 1.75; color: #dde3f5; }
.reasoning-box {
    background: #060912; border: 1px solid #1e2640; border-radius: 10px; padding: 14px;
    font-family: 'Space Mono', monospace; font-size: 10px; line-height: 1.7; color: #7a8ab0;
    max-height: 200px; overflow-y: auto; white-space: pre-wrap; word-break: break-word;
}
.pipeline-wrap {
    display: flex; align-items: center; background: #0b0f1e;
    border: 1px solid #1e2640; border-radius: 12px;
    padding: 14px 20px; gap: 4px; overflow-x: auto; margin-bottom: 16px;
}
.pipe-node { display: flex; flex-direction: column; align-items: center; gap: 5px; min-width: 72px; }
.pipe-icon {
    width: 38px; height: 38px; border-radius: 10px; background: #101526;
    border: 1px solid #1e2640; display: flex; align-items: center; justify-content: center; font-size: 16px;
}
.pipe-icon.active { border-color: #2d7aff; background: rgba(45,122,255,0.12); box-shadow: 0 0 14px rgba(45,122,255,0.3); }
.pipe-icon.done   { border-color: #00e5aa; background: rgba(0,229,170,0.08); }
.pipe-label { font-family: 'Space Mono', monospace; font-size: 8px; letter-spacing: 0.5px; color: #3d4d70; }
.pipe-label.active { color: #2d7aff; }
.pipe-label.done   { color: #00e5aa; }
.pipe-arrow { flex: 1; min-width: 16px; height: 1px; background: #1e2640; margin-bottom: 16px; }
.scores-wrap { display: grid; grid-template-columns: repeat(auto-fill, minmax(110px, 1fr)); gap: 10px; }
.score-chip {
    background: #101526; border: 1px solid #1e2640;
    border-radius: 12px; padding: 14px 10px; text-align: center;
}
.score-val { font-size: 24px; font-weight: 800; line-height: 1; }
.score-name { font-family: 'Space Mono', monospace; font-size: 8px; color: #3d4d70; margin-top: 5px; letter-spacing: 0.5px; }
.score-bar { height: 3px; border-radius: 3px; background: #1e2640; margin-top: 8px; overflow: hidden; }
.score-fill { height: 100%; border-radius: 3px; }
.good { color: #00e5aa; } .fill-good { background: #00e5aa; }
.mid  { color: #ffd166; } .fill-mid  { background: #ffd166; }
.bad  { color: #ff5c7a; } .fill-bad  { background: #ff5c7a; }
.tag { display: inline-block; font-family: 'Space Mono', monospace; font-size: 9px; letter-spacing: 0.5px; padding: 3px 8px; border-radius: 100px; }
.tag-verified   { background: rgba(0,229,170,0.1); color: #00e5aa; border: 1px solid rgba(0,229,170,0.3); }
.tag-unverified { background: rgba(255,92,122,0.1); color: #ff5c7a; border: 1px solid rgba(255,92,122,0.3); }
.page-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }
.page-chip {
    background: #101526; border: 1px solid #2a3458;
    border-radius: 6px; font-family: 'Space Mono', monospace; font-size: 10px; padding: 4px 10px; color: #7a8ab0;
}
.file-item {
    display: flex; align-items: center; gap: 10px;
    background: #101526; border: 1px solid #1e2640;
    border-radius: 10px; padding: 10px 12px; margin-bottom: 8px;
}
.file-item-meta { flex: 1; min-width: 0; }
.file-item-name { font-size: 12px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.file-item-info { font-family: 'Space Mono', monospace; font-size: 9px; color: #3d4d70; margin-top: 2px; }
.fsr { color: #00e5aa; background: rgba(0,229,170,0.1); border: 1px solid rgba(0,229,170,0.2); border-radius: 100px; padding: 2px 8px; font-size: 9px; font-family: 'Space Mono', monospace; }
.fsi { color: #ffd166; background: rgba(255,209,102,0.1); border: 1px solid rgba(255,209,102,0.2); border-radius: 100px; padding: 2px 8px; font-size: 9px; font-family: 'Space Mono', monospace; }
.fse { color: #ff5c7a; background: rgba(255,92,122,0.1); border: 1px solid rgba(255,92,122,0.2); border-radius: 100px; padding: 2px 8px; font-size: 9px; font-family: 'Space Mono', monospace; }

.stTextInput input, .stTextArea textarea {
    background: #101526 !important; border: 1px solid #2a3458 !important;
    border-radius: 10px !important; color: #dde3f5 !important; font-family: 'Syne', sans-serif !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #2d7aff !important; box-shadow: 0 0 0 3px rgba(45,122,255,0.12) !important;
}
.stButton > button {
    background: linear-gradient(135deg, #2d7aff, #1a4fff) !important;
    color: white !important; border: none !important; border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important; font-weight: 700 !important;
    padding: 10px 24px !important; box-shadow: 0 4px 20px rgba(45,122,255,0.3) !important;
    width: 100% !important;
}
.stButton > button:hover { box-shadow: 0 6px 28px rgba(45,122,255,0.45) !important; }
[data-testid="stFileUploader"] {
    background: #0b0f1e !important; border: 2px dashed #2a3458 !important; border-radius: 12px !important;
}
.stCheckbox > label { color: #7a8ab0 !important; font-family: 'Space Mono', monospace !important; font-size: 11px !important; }
.stTabs [data-baseweb="tab-list"] { background: transparent !important; border-bottom: 1px solid #1e2640 !important; gap: 0 !important; }
.stTabs [data-baseweb="tab"] {
    background: transparent !important; color: #3d4d70 !important;
    font-family: 'Space Mono', monospace !important; font-size: 10px !important;
    letter-spacing: 0.8px !important; text-transform: uppercase !important;
    border-bottom: 2px solid transparent !important; padding: 12px 20px !important;
}
.stTabs [aria-selected="true"] { color: #2d7aff !important; border-bottom-color: #2d7aff !important; }
.stTabs [data-baseweb="tab-panel"] { background: transparent !important; padding-top: 20px !important; }
hr { border-color: #1e2640 !important; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1.5rem !important; max-width: 1400px !important; }
</style>
""", unsafe_allow_html=True)


# ─── SESSION STATE ───
for key, default in [
    ("backend_url", ""),
    ("connected", False),
    ("documents", {}),
    ("last_result", None),
    ("query_history", []),
]:
    if key not in st.session_state:
        st.session_state[key] = default


# ─── HELPERS ───
def api_call(path, method="GET", files=None, json_data=None):

    if not st.session_state.backend_url:
        return None, "Backend URL not set"

    url = st.session_state.backend_url.rstrip("/") + path

    try:

        if method == "GET":

            r = requests.get(
                url,
                timeout=300,
                verify=False
            )

        elif method == "POST":

            r = requests.post(
                url,
                files=files,
                json=json_data,
                timeout=300,
                verify=False
            )

        else:
            return None, f"Unsupported method: {method}"

        r.raise_for_status()

        try:
            return r.json(), None
        except:
            return {"success": True}, None

    except requests.exceptions.ConnectionError as e:
        return None, f"Connection Error: {str(e)}"

    except requests.exceptions.Timeout:
        return None, "Request timed out."

    except requests.exceptions.HTTPError as e:
        return None, f"HTTP Error: {str(e)}"

    except Exception as e:
        return None, str(e)


def score_color(key, val):
    if key == "hallucination":
        return "good" if val < 0.3 else ("mid" if val < 0.6 else "bad")
    return "good" if val >= 0.7 else ("mid" if val >= 0.4 else "bad")


def render_pipeline(active_stage=None, all_done=False):
    stages = [("🔍","RETRIEVE"), ("🧠","PLAN"), ("🧮","REASON"), ("✅","VERIFY"), ("✨","REFINE")]
    names  = [s[1] for s in stages]
    active_idx = names.index(active_stage) if active_stage in names else -1

    html = '<div class="pipeline-wrap">'
    for i, (icon, name) in enumerate(stages):
        if all_done:
            ic, lc = "pipe-icon done", "pipe-label done"
        elif i < active_idx:
            ic, lc = "pipe-icon done", "pipe-label done"
        elif i == active_idx:
            ic, lc = "pipe-icon active", "pipe-label active"
        else:
            ic, lc = "pipe-icon", "pipe-label"
        html += f'<div class="pipe-node"><div class="{ic}">{icon}</div><div class="{lc}">{name}</div></div>'
        if i < len(stages) - 1:
            html += '<div class="pipe-arrow"></div>'
    html += "</div>"
    return html


def render_scores(scores):
    labels = {"faithfulness":"Faithful","relevance":"Relevant","completeness":"Complete",
               "coherence":"Coherent","multimodal":"Multimodal","hallucination":"Hallucin."}
    html = '<div class="scores-wrap">'
    for key, label in labels.items():
        if key not in scores: continue
        val = scores[key]; pct = int(val * 100); cls = score_color(key, val)
        html += (f'<div class="score-chip"><div class="score-val {cls}">{pct}'
                 f'<span style="font-size:13px">%</span></div>'
                 f'<div class="score-name">{label}</div>'
                 f'<div class="score-bar"><div class="score-fill fill-{cls}" style="width:{pct}%"></div></div></div>')
    html += "</div>"
    return html


# ═══════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class="mrag-header">
        <div class="mrag-logo-mark">🧠</div>
        <div>
            <div class="mrag-logo-title">M<span>RAG</span></div>
            <div class="mrag-logo-sub">Multimodal Agentic RAG</div>
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="card-label">🔗 BACKEND CONNECTION</div>', unsafe_allow_html=True)

    url_input = st.text_input("url", value=st.session_state.backend_url,
                               placeholder="https://your-domain.ngrok-free.app",
                               label_visibility="collapsed")

    c1, c2 = st.columns([2, 1])
    with c1:
     if st.button("Connect", key="btn_connect"):

        backend = url_input.strip()

        if backend:

            st.session_state.backend_url = backend

            try:

                r = requests.get(
                    backend + "/health",
                    timeout=20,
                    verify=False
                )

                if r.status_code == 200:

                    st.session_state.connected = True

                    d2, _ = api_call("/documents")

                    if d2:
                        st.session_state.documents = {
                            d["doc_id"]: d
                            for d in d2.get("documents", [])
                        }

                    st.success("Connected!")
                    st.rerun()

                else:
                    st.session_state.connected = False
                    st.error("Backend not responding.")

            except Exception as e:
                st.session_state.connected = False
                st.error(str(e))

        else:
            st.warning("Enter a URL first.")
    with c2:
        if st.session_state.connected:
            st.markdown('<div class="status-badge online"><span class="status-dot"></span>LIVE</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="status-badge offline"><span class="status-dot"></span>OFF</div>', unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    st.markdown('<div class="card-label">📎 UPLOAD DOCUMENTS</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader("pdf", type=["pdf"], accept_multiple_files=True, label_visibility="collapsed")

    if uploaded:
        ingested_names = {d["filename"] for d in st.session_state.documents.values()}
        for f in uploaded:
            if f.name not in ingested_names:
                if not st.session_state.connected:
                    st.error("Connect to backend first."); break
                with st.spinner(f"Ingesting {f.name}..."):
                    data, err = api_call(
    "/ingest",
    method="POST",
    files={
        "file": (
            f.name,
            f.getvalue(),
            "application/pdf"
        )
    }
)
                if data:
                    st.session_state.documents[data["doc_id"]] = data
                    st.success(f"✓ {f.name} — {data['pages_indexed']} pages")
                else:
                    st.error(f"Failed: {err}")

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown('<div class="card-label">📚 INGESTED DOCS</div>', unsafe_allow_html=True)

    docs = list(st.session_state.documents.values())
    if not docs:
        st.markdown('<div style="color:#3d4d70;font-size:12px;padding:6px 0">No documents yet</div>', unsafe_allow_html=True)
    else:
        for d in docs:
            s = d.get("status", "ready")
            sc = "fsr" if s == "ready" else ("fsi" if s == "ingesting" else "fse")
            st.markdown(f"""
            <div class="file-item">
                <span style="font-size:18px">📄</span>
                <div class="file-item-meta">
                    <div class="file-item-name">{d['filename']}</div>
                    <div class="file-item-info">{d.get('pages',0)} pages</div>
                </div>
                <span class="{sc}">{s}</span>
            </div>""", unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(f'<div style="font-family:\'Space Mono\',monospace;font-size:9px;color:#3d4d70;text-align:center">{len(docs)} DOCUMENT{"S" if len(docs)!=1 else ""} INDEXED</div>', unsafe_allow_html=True)


# ═══════════════════════════════════
# MAIN TABS
# ═══════════════════════════════════
tab_query, tab_docs, tab_pipeline = st.tabs(["⚡ Query", "📚 Documents", "🔀 Pipeline"])


# ── TAB 1: QUERY ──
with tab_query:

    pipe_box = st.empty()
    pipe_box.markdown(render_pipeline(), unsafe_allow_html=True)

    question = st.text_area("Question", placeholder="Ask anything about your documents...",
                             height=100, label_visibility="collapsed")

    c1, c2, c3 = st.columns([3, 1.2, 1.2])
    with c1:
        ground_truth = st.text_input("gt", placeholder="Ground truth (optional, for eval)",
                                      label_visibility="collapsed")
    with c2:
        run_eval = st.checkbox("Run Eval Metrics", value=True)
    with c3:
        run_btn = st.button("▶  Run Agent", key="btn_run")

    st.markdown("<hr>", unsafe_allow_html=True)

    if run_btn:
        if not st.session_state.connected:
            st.error("Connect to backend first.")
        elif not question.strip():
            st.warning("Enter a question.")
        else:
            stages = ["RETRIEVE", "PLAN", "REASON", "VERIFY", "REFINE"]
            for stage in stages:
                pipe_box.markdown(render_pipeline(stage), unsafe_allow_html=True)
                time.sleep(0.45)

            with st.spinner("Agent is thinking..."):
                data, err = api_call("/query", method="POST",
                                      json_data={
    "question": question,
    "ground_truth": ground_truth,
    "run_eval": run_eval
})

            pipe_box.markdown(render_pipeline(all_done=True), unsafe_allow_html=True)

            if err:
                st.error(f"Query failed: {err}")
            else:
                st.session_state.last_result = data
                st.session_state.query_history.append({
                    "question": question,
                    "answer": data.get("answer", ""),
                    "total_ms": data.get("total_ms", 0),
                })

    result = st.session_state.last_result
    if result:
        verified = result.get("verified", False)
        vtag = f'<span class="tag tag-{"verified" if verified else "unverified"}">{"VERIFIED" if verified else "UNVERIFIED"}</span>'

        st.markdown(f"""
        <div class="mrag-card-accent">
            <div class="card-label card-label-blue">✨ FINAL ANSWER &nbsp; {vtag}</div>
            <div class="answer-text">{result.get('answer','No answer returned.')}</div>
        </div>""", unsafe_allow_html=True)

        col_r, col_p = st.columns(2)

        with col_r:
            st.markdown(f"""
            <div class="mrag-card">
                <div class="card-label">🧮 AGENT REASONING</div>
                <div class="reasoning-box">{result.get('reasoning','No reasoning data.')}</div>
            </div>""", unsafe_allow_html=True)

        with col_p:
            pages = result.get("retrieved_pages", [])
            chips = "".join([f'<span class="page-chip">Page {p}</span>' for p in pages])
            hits  = result.get("retrieved_hits", [])
            snips = ""
            for h in hits[:3]:
                txt = (h.get("raw_text") or "")[:220]
                snips += (f'<div style="background:#060912;border:1px solid #1e2640;border-radius:8px;'
                          f'padding:10px;margin-top:8px">'
                          f'<div style="font-family:\'Space Mono\',monospace;font-size:8px;color:#3d4d70;margin-bottom:5px">PAGE {h.get("page_num","?")}</div>'
                          f'<div style="font-size:11px;color:#7a8ab0;line-height:1.5">{txt}{"..." if len(h.get("raw_text",""))>220 else ""}</div></div>')

            st.markdown(f"""
            <div class="mrag-card">
                <div class="card-label">📖 RETRIEVED PAGES</div>
                <div class="page-chips">{chips if chips else '<span style="color:#3d4d70;font-size:12px">None</span>'}</div>
                {snips}
            </div>""", unsafe_allow_html=True)

        scores = result.get("eval_scores", {})
        ms     = result.get("total_ms", 0)
        if scores:
            st.markdown(f"""
            <div class="mrag-card">
                <div class="card-label" style="display:flex;justify-content:space-between">
                    <span>📊 EVAL SCORES</span>
                    <span style="color:#2d7aff;font-family:'Space Mono',monospace;font-size:9px">{ms:.0f}ms total</span>
                </div>
                {render_scores(scores)}
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="mrag-card">
                <div class="card-label" style="display:flex;justify-content:space-between">
                    <span>⏱ LATENCY</span>
                    <span style="color:#2d7aff;font-family:'Space Mono',monospace;font-size:9px">{ms:.0f}ms</span>
                </div>
                <div style="color:#3d4d70;font-size:12px">Eval metrics off or OpenRouter key not configured.</div>
            </div>""", unsafe_allow_html=True)

    elif not run_btn:
        st.markdown("""
        <div class="mrag-card" style="text-align:center;padding:48px">
            <div style="font-size:40px;opacity:0.25;margin-bottom:12px">💬</div>
            <div style="color:#3d4d70;font-size:13px;line-height:1.6">Upload a PDF from the sidebar,<br>then ask a question to get started.</div>
        </div>""", unsafe_allow_html=True)


# ── TAB 2: DOCUMENTS ──
with tab_docs:
    h1, h2 = st.columns([5, 1])
    with h1:
        st.markdown(f'<div style="font-size:20px;font-weight:800;margin-bottom:16px">Document Library <span style="font-family:\'Space Mono\',monospace;font-size:12px;color:#3d4d70;font-weight:400">({len(st.session_state.documents)})</span></div>', unsafe_allow_html=True)
    with h2:
        if st.button("↻ Refresh", key="btn_refresh"):
            if st.session_state.connected:
                d, _ = api_call("/documents")
                if d:
                    st.session_state.documents = {x["doc_id"]: x for x in d.get("documents", [])}
                    st.rerun()

    docs = list(st.session_state.documents.values())
    if not docs:
        st.markdown("""
        <div class="mrag-card" style="text-align:center;padding:50px">
            <div style="font-size:40px;opacity:0.25;margin-bottom:12px">📭</div>
            <div style="color:#3d4d70;font-size:13px">No documents yet. Upload a PDF from the sidebar.</div>
        </div>""", unsafe_allow_html=True)
    else:
        cols = st.columns(3)
        for i, d in enumerate(docs):
            s = d.get("status", "ready")
            sc = "fsr" if s == "ready" else ("fsi" if s == "ingesting" else "fse")
            with cols[i % 3]:
                st.markdown(f"""
                <div class="mrag-card">
                    <div style="display:flex;align-items:flex-start;gap:12px;margin-bottom:12px">
                        <div style="width:42px;height:42px;border-radius:10px;background:rgba(255,92,122,0.1);
                             border:1px solid rgba(255,92,122,0.2);display:flex;align-items:center;
                             justify-content:center;font-size:20px;flex-shrink:0">📄</div>
                        <div style="min-width:0">
                            <div style="font-size:13px;font-weight:700;word-break:break-all;line-height:1.3">{d['filename']}</div>
                            <div style="font-family:'Space Mono',monospace;font-size:9px;color:#3d4d70;margin-top:3px">ID: {d.get('doc_id','')}</div>
                        </div>
                    </div>
                    <div style="display:flex;align-items:center;justify-content:space-between;
                         border-top:1px solid #1e2640;padding-top:10px">
                        <span class="{sc}">{s}</span>
                        <span style="font-family:'Space Mono',monospace;font-size:9px;color:#3d4d70">{d.get('pages',0)} pages</span>
                    </div>
                </div>""", unsafe_allow_html=True)

    if st.session_state.query_history:
        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown('<div style="font-size:16px;font-weight:800;margin-bottom:12px">Query History</div>', unsafe_allow_html=True)
        for q in reversed(st.session_state.query_history[-10:]):
            ans_preview = q["answer"][:200] + ("..." if len(q["answer"]) > 200 else "")
            st.markdown(f"""
            <div class="mrag-card" style="margin-bottom:8px">
                <div style="font-size:13px;font-weight:600;margin-bottom:6px">Q: {q['question']}</div>
                <div style="font-size:12px;color:#7a8ab0;line-height:1.5">{ans_preview}</div>
                <div style="font-family:'Space Mono',monospace;font-size:9px;color:#3d4d70;margin-top:8px">{q['total_ms']:.0f}ms</div>
            </div>""", unsafe_allow_html=True)


# ── TAB 3: PIPELINE ──
with tab_pipeline:
    st.markdown('<div style="font-size:20px;font-weight:800;margin-bottom:20px">Agent Architecture</div>', unsafe_allow_html=True)

    nodes = [
        ("🔍", "RETRIEVE NODE",     "Encodes the query with all-MiniLM-L6-v2 and performs cosine similarity search against Qdrant. Returns top-8 matching page chunks with raw text, visual summaries, and page numbers."),
        ("🧠", "PLAN NODE",         "Qwen2.5-VL-7B decomposes the query into minimal logical reasoning steps. Outputs structured JSON with step + objective pairs. Fallback plan triggered if JSON parsing fails."),
        ("🧮", "REASON NODE",       "Multimodal reasoning over up to 12 text chunks + 3 page images. Extracts exact facts, numbers, and named entities grounded to specific page numbers. Context capped at 16,000 chars for VRAM safety."),
        ("✅", "VERIFY NODE",       "Self-checks reasoning for factual correctness, numeric accuracy, evidence grounding, and hallucinations. Returns a confidence score 0-1. Always proceeds to Refine to ensure answer generation."),
        ("✨", "REFINE NODE",       "Synthesizes reasoning into a final extractive answer. Preserves all list items, exact numbers, and named entities. No summarization or compression. Single factual paragraph output."),
        ("📊", "DEEPEVAL METRICS",  "Evaluated by OpenRouter judge LLM across 5 axes: Faithfulness, Relevance, Completeness, Coherence, and Multimodal Usage. Hallucination = 1 - Faithfulness."),
    ]

    for icon, title, desc in nodes:
        st.markdown(f"""
        <div class="mrag-card">
            <div style="display:flex;align-items:center;gap:12px;margin-bottom:8px">
                <div style="width:36px;height:36px;border-radius:10px;background:rgba(45,122,255,0.1);
                     border:1px solid rgba(45,122,255,0.2);display:flex;align-items:center;
                     justify-content:center;font-size:16px;flex-shrink:0">{icon}</div>
                <div class="card-label card-label-blue" style="margin:0">{title}</div>
            </div>
            <div style="font-size:13px;color:#7a8ab0;line-height:1.6">{desc}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:16px;font-weight:800;margin-bottom:14px">LangGraph Flow</div>', unsafe_allow_html=True)
    st.markdown(render_pipeline(all_done=False), unsafe_allow_html=True)
    st.markdown('<div style="font-family:\'Space Mono\',monospace;font-size:10px;color:#3d4d70;text-align:center;margin-top:8px">RETRIEVE → PLAN → REASON → VERIFY → REFINE → END</div>', unsafe_allow_html=True)
