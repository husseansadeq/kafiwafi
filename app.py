import streamlit as st

st.set_page_config(page_title="Al-Kafi Al-Wafi | الكافي الوافي", page_icon="🏥", layout="wide")

# ===================== PASSWORD GATE =====================
APP_PASSWORD = "nmas2024"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        login_box = st.container(border=True)
        login_box.markdown("## 🔐 Al-Kafi Al-Wafi")
        login_box.markdown("**الكافي الوافي — Medical AI Assistant**")
        login_box.markdown("---")
        login_box.markdown("This application is password protected.")
        pwd = login_box.text_input("Enter password | أدخل كلمة المرور", type="password", placeholder="••••••••")
        if login_box.button("🔓 Unlock | فتح", type="primary", use_container_width=True):
            if pwd == APP_PASSWORD:
                st.session_state.authenticated = True
                st.rerun()
            else:
                login_box.error("❌ Wrong password | كلمة المرور خاطئة")
        login_box.markdown("---")
        login_box.caption("Default password: `nmas2024` — change it in app.py line 6")
    st.stop()
# =========================================================

try:
    from nmas_router import NMASRouter, TaskConfig, Mode, Audience
    from engines.safety_engine import SafetyEngine
    from engines.evidence_engine import EvidenceEngine
    from engines.reasoning_engine import ReasoningEngine
    from engines.demo_engine import DemoEngine
    from quality.validation_pipeline import ValidationPipeline
    from clients.openai_client import ChatGPTClient
    from clients.deepseek_client import DeepSeekClient
    from clients.claude_client import ClaudeClient
    from clients.gemini_client import GeminiClient
    from clients.kimi_client import KimiClient
    from clients.notebooklm_client import NotebookLMClient
    from database.ledger import CumulativeLedger
    from locales.arabic_ui import ArabicUI
    from workflow.orchestrator import GenerationOrchestrator
    IMPORTS_OK = True
except ImportError as e:
    IMPORTS_OK = False
    IMPORT_ERROR = str(e)

if "pinned_topics" not in st.session_state:
    st.session_state.pinned_topics = []
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""
if "show_pin_manager" not in st.session_state:
    st.session_state.show_pin_manager = False

with st.sidebar:
    st.title("🏥 الكافي الوافي")
    st.markdown("**Al-Kafi Al-Wafi**")
    st.markdown("---")

    mode_options = {
        "complete_topic": "📚 Complete Topic (21 sections)",
        "quick_review": "⚡ Quick Review",
        "board_review": "📝 Board Review",
        "consultant_level": "👨‍⚕️ Consultant Level",
        "emergency_icu": "🚨 Emergency/ICU",
        "drug_monograph": "💊 Drug Monograph",
        "procedure_guide": "🔧 Procedure Guide",
        "comparison": "⚖️ Comparison",
        "evidence_guideline": "📊 Evidence Guideline",
        "source_locked_coverage": "🔒 Source-Locked Coverage",
        "author_textbook": "✍️ Author Textbook",
        "patient_education": "👥 Patient Education",
        "student_resident": "🎓 Student/Resident"
    }
    selected_mode = st.selectbox("Select mode", options=list(mode_options.keys()), format_func=lambda x: mode_options[x])

    st.markdown("---")
    selected_audience = st.radio("Target audience", options=["student", "resident", "board", "consultant"], format_func=lambda x: {"student": "🎓 Student", "resident": "👨‍⚕️ Resident", "board": "📝 Board", "consultant": "⭐ Consultant"}[x])

    st.markdown("---")
    selected_language = st.radio("Language", options=["en", "ar", "both"], format_func=lambda x: {"en": "🇺🇸 English", "ar": "🇸🇦 Arabic", "both": "🔄 Bilingual"}[x])

    st.markdown("---")
    st.subheader("🤖 AI Models (6)")
    available_models = ["ChatGPT", "DeepSeek", "Claude", "Gemini", "Kimi"]
    selected_models = st.multiselect("Select models to run", available_models, default=["DeepSeek"])

    st.markdown("---")
    use_demo = st.toggle("🎭 Demo Mode (no API needed)", value=False, help="Generates realistic medical content locally without calling any AI API.")

    st.markdown("---")
    st.subheader("🔑 API Keys (paste here)")
    st.caption("Keys are only stored in this session. They override secrets.toml.")
    key_openai = st.text_input("🔵 OpenAI Key", type="password", value="", help="ChatGPT / GPT-4")
    key_deepseek = st.text_input("🟢 DeepSeek Key", type="password", value="", help="DeepSeek-V3 / R1")
    key_claude = st.text_input("🟣 Claude Key", type="password", value="", help="Claude 3 Sonnet / Opus")
    key_gemini = st.text_input("🟡 Gemini Key", type="password", value="", help="Gemini 1.5 Flash / Pro")
    key_kimi = st.text_input("🌙 Kimi Key", type="password", value="", help="Moonshot AI / Kimi")

    st.markdown("---")
    st.subheader("📌 My Secret Pins")
    st.caption("Your private pinned topics. Only you see these.")

    if st.session_state.pinned_topics:
        pinned_cols = st.columns(2)
        for idx, ptopic in enumerate(st.session_state.pinned_topics):
            col = pinned_cols[idx % 2]
            c1, c2 = col.columns([4, 1])
            if c1.button(ptopic, key=f"pin_{idx}", use_container_width=True):
                st.session_state.last_topic = ptopic
                st.rerun()
            if c2.button("✕", key=f"delpin_{idx}"):
                st.session_state.pinned_topics.pop(idx)
                st.rerun()
    else:
        st.info("No pins yet. Add your secret topics below.")

    if st.button("➕ Add / Manage Pins", use_container_width=True):
        st.session_state.show_pin_manager = not st.session_state.show_pin_manager

    if st.session_state.show_pin_manager:
        with st.container(border=True):
            st.markdown("**Add New Pin**")
            new_pin = st.text_input("Topic name", placeholder="e.g., My Secret Topic", key="new_pin_input")
            if st.button("📌 Pin It", use_container_width=True, key="add_pin_btn"):
                if new_pin and new_pin not in st.session_state.pinned_topics:
                    st.session_state.pinned_topics.append(new_pin)
                    st.session_state.show_pin_manager = False
                    st.rerun()
                elif new_pin in st.session_state.pinned_topics:
                    st.warning("Already pinned.")
            if st.button("🗑️ Clear All Pins", use_container_width=True, key="clear_pins_btn"):
                st.session_state.pinned_topics = []
                st.session_state.show_pin_manager = False
                st.rerun()

    st.markdown("---")
    if st.button("🔒 Lock App | قفل التطبيق", use_container_width=True):
        st.session_state.authenticated = False
        st.rerun()

    st.caption("NMAS v1.0.0 | 6 AI Models")

st.title("Al-Kafi Al-Wafi | الكافي الوافي")
st.markdown("*NMAS — Powered by 6 AI Models: ChatGPT + DeepSeek + Claude + Gemini + Kimi + NotebookLM*")

if not IMPORTS_OK:
    st.error(f"❌ Import Error: {IMPORT_ERROR}")
    st.info("Make sure all project files are in the same folder.")
else:
    if not st.session_state.last_topic:
        st.markdown("---")
        welcome = st.container(border=True)
        welcome.markdown("## 📌 Welcome to Al-Kafi Al-Wafi")
        welcome.markdown("""
        **Al-Kafi Al-Wafi (الكافي الوافي)** is your AI-powered medical study companion powered by **6 AI models**.

        **How to use:**
        1. Pick a **mode** from the sidebar (Complete Topic, Quick Review, Board Review, etc.)
        2. Choose your **target audience** (Student → Consultant)
        3. Select your **language** (English, Arabic, or Bilingual)
        4. Pick **one or more AI models** and paste your API keys (or use 🎭 Demo Mode)
        5. Enter a **topic** and click **🚀 Generate**

        **Quick Start — click any of your pinned topics in the sidebar** or type your own below.
        """)
        welcome.markdown("---")

        if st.session_state.pinned_topics:
            welcome.markdown("### Your Pinned Topics")
            pin_cols = welcome.columns(min(len(st.session_state.pinned_topics), 5))
            for idx, ptopic in enumerate(st.session_state.pinned_topics[:5]):
                if pin_cols[idx].button(f"📌 {ptopic}", use_container_width=True, key=f"wpin_{idx}"):
                    st.session_state.last_topic = ptopic
                    st.rerun()
        else:
            welcome.info("💡 **Tip:** Add your secret topics in the sidebar under 'My Secret Pins' for one-click access. No one else sees them.")
            welcome.info("💡 **Tip:** Enable 🎭 Demo Mode in the sidebar to test instantly without an API key.")
        st.markdown("---")

    col1, col2 = st.columns([3, 1])
    with col1:
        topic = st.text_input("Topic | الموضوع", value=st.session_state.last_topic, placeholder="e.g., Acute Asthma Exacerbation, Sepsis, Diabetes...")
    with col2:
        generate_btn = st.button("🚀 Generate | توليد", type="primary", use_container_width=True)

    source_text = st.text_area("Source Material (optional)", height=150, placeholder="Paste clinical text, article excerpt, or case notes here...")

    if use_demo:
        st.info("🎭 Demo Mode is ON — content will be generated locally without API calls.")

    if generate_btn:
        if not topic:
            st.warning("⚠️ Enter a topic first")
        elif not selected_models:
            st.warning("⚠️ Select at least one AI model from the sidebar")
        else:
            secrets_dict = dict(st.secrets) if hasattr(st, "secrets") else {}
            if key_openai: secrets_dict["OPENAI_API_KEY"] = key_openai
            if key_deepseek: secrets_dict["DEEPSEEK_API_KEY"] = key_deepseek
            if key_claude: secrets_dict["ANTHROPIC_API_KEY"] = key_claude
            if key_gemini: secrets_dict["GEMINI_API_KEY"] = key_gemini
            if key_kimi: secrets_dict["KIMI_API_KEY"] = key_kimi

            orch = GenerationOrchestrator(secrets_dict, use_demo=use_demo)
            orch.register_clients()

            with st.spinner("Routing task and building prompts..."):
                result = orch.generate(
                    topic=topic,
                    mode_str=selected_mode,
                    audience_str=selected_audience,
                    language=selected_language,
                    source_text=source_text,
                    selected_models=selected_models
                )

            st.success(f"✅ Generated: **{result['topic']}** | Mode: {mode_options[result['mode']]} | Audience: {result['audience'].upper()}")

            if result["safety"]["emergencies"]:
                st.error("🚨 EMERGENCY KEYWORDS DETECTED — this topic/output mentions time-critical clinical terms")
                with st.expander("⚠️ Details: which keywords, and what they mean", expanded=True):
                    for item in result["safety"]["emergencies"]:
                        st.markdown(f"- **{item['keyword']}** → {item['action']}")
                    st.caption("This is an automated keyword flag from the Safety Engine, not a clinical judgment. It does not block generation — review the full output before using it for real patient care.")

            tab_labels = ["📋 Sections"] + [f"🤖 {m}" for m in selected_models] + ["🔍 Prompt & Safety"]
            tabs = st.tabs(tab_labels)

            with tabs[0]:
                st.subheader("Structured Sections")
                if not result["sections"]:
                    st.info("No sections defined for this mode.")
                else:
                    for sec in result["sections"]:
                        with st.expander(f"▶ {sec.replace('_', ' ').title()}"):
                            st.info("Content for this section appears in the model output tabs above. Use the headings to navigate.")

            for i, model in enumerate(selected_models):
                with tabs[i + 1]:
                    st.subheader(f"{model} Output")
                    output = result["results"].get(model, "No output")
                    if "not configured" in output or "Error" in output:
                        st.warning(output)
                    else:
                        st.markdown(output)

            with tabs[-1]:
                st.subheader("Generated Prompt")
                st.code(result["prompt"], language="markdown")
                st.subheader("Sections Requested")
                st.write(result["sections"])
                st.subheader("Safety Check")
                st.json(result["safety"])
                st.subheader("Route Metadata")
                st.json(result["route"])
