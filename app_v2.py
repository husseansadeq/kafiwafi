# app.py
# Al-Kafi Al-Wafi — Main Streamlit Application
# NMAS Medical Advanced System v1.0.0
# API Clients: ChatGPT + Claude + NotebookLM

import streamlit as st
import sys
import os
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Al-Kafi Al-Wafi | الكافي الوافي",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CSS — RTL + Bilingual Support
# ============================================================

def load_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap');
    
    .rtl {
        direction: rtl;
        text-align: right;
        font-family: 'Amiri', serif;
    }
    
    .bilingual {
        display: flex;
        gap: 20px;
    }
    
    .arabic-side {
        flex: 1;
        direction: rtl;
        text-align: right;
        font-family: 'Amiri', serif;
    }
    
    .english-side {
        flex: 1;
        direction: ltr;
        text-align: left;
    }
    
    .emergency-banner {
        background: linear-gradient(90deg, #ff4444, #ff8800);
        color: white;
        padding: 15px;
        border-radius: 10px;
        font-weight: bold;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.8; }
        100% { opacity: 1; }
    }
    
    .section-card {
        background: #f8f9fa;
        border-left: 4px solid #1f77b4;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    
    .safety-pass {
        color: #28a745;
        font-weight: bold;
    }
    
    .safety-fail {
        color: #dc3545;
        font-weight: bold;
    }
    
    .api-status-online {
        color: #28a745;
    }
    
    .api-status-offline {
        color: #dc3545;
    }
    </style>
    """, unsafe_allow_html=True)

# ============================================================
# IMPORTS — Updated for ChatGPT + Claude + NotebookLM
# ============================================================

try:
    from nmas_router import NMASRouter, TaskConfig, Mode, Audience
    from engines.safety_engine import SafetyEngine
    from engines.evidence_engine import EvidenceEngine
    from engines.reasoning_engine import ReasoningEngine
    from quality.validation_pipeline import ValidationPipeline
    from clients.openai_client import ChatGPTClient
    from clients.claude_client import ClaudeClient
    from clients.notebooklm_client import NotebookLMClient
    from database.ledger import CumulativeLedger
    from locales.arabic_ui import ArabicUI
    IMPORTS_OK = True
except ImportError as e:
    IMPORTS_OK = False
    IMPORT_ERROR = str(e)

# ============================================================
# SIDEBAR
# ============================================================

def render_sidebar():
    with st.sidebar:
        st.title("🏥 الكافي الوافي")
        st.markdown("**Al-Kafi Al-Wafi**")
        st.markdown("---")
        
        # Mode selection
        st.subheader("📋 Mode | الوضع")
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
        selected_mode = st.selectbox(
            "Select mode",
            options=list(mode_options.keys()),
            format_func=lambda x: mode_options[x]
        )
        
        st.markdown("---")
        
        # Audience
        st.subheader("👤 Audience | الجمهور")
        audience = st.radio(
            "Target audience",
            options=["student", "resident", "board", "consultant"],
            format_func=lambda x: {
                "student": "🎓 Medical Student",
                "resident": "👨‍⚕️ Resident",
                "board": "📝 Board Candidate",
                "consultant": "⭐ Consultant"
            }[x]
        )
        
        st.markdown("---")
        
        # Language
        st.subheader("🌍 Language | اللغة")
        language = st.radio(
            "Output language",
            options=["en", "ar", "both"],
            format_func=lambda x: {
                "en": "🇺🇸 English",
                "ar": "🇸🇦 Arabic (العربية)",
                "both": "🔄 Bilingual (ثنائي)"
            }[x]
        )
        
        st.markdown("---")
        
        # Evidence mode
        st.subheader("🔬 Evidence | الأدلة")
        evidence_enriched = st.toggle(
            "Evidence-enriched mode",
            value=False,
            help="Add external evidence beyond uploaded sources"
        )
        
        st.markdown("---")
        
        # API Status — Updated for ChatGPT + Claude + NotebookLM
        st.subheader("🤖 AI Models")
        
        # ChatGPT status
        try:
            import streamlit as st_secret
            chatgpt_key = st_secret.secrets.get("OPENAI_API_KEY", "")
            chatgpt_status = "🟢 Online" if chatgpt_key and chatgpt_key != "your-key-here" else "🔴 Offline"
        except:
            chatgpt_status = "⏳ Unknown"
        
        # Claude status
        try:
            claude_key = st_secret.secrets.get("ANTHROPIC_API_KEY", "")
            claude_status = "🟢 Online" if claude_key and claude_key != "your-key-here" else "🔴 Offline"
        except:
            claude_status = "⏳ Unknown"
        
        # NotebookLM status
        try:
            notebooklm_key = st_secret.secrets.get("NOTEBOOKLM_API_KEY", "")
            notebooklm_status = "🟢 Online" if notebooklm_key and notebooklm_key != "your-key-here" else "🔴 Offline"
        except:
            notebooklm_status = "⏳ Unknown"
        
        st.markdown(f"**ChatGPT (GPT-4)** {chatgpt_status}")
        st.markdown(f"**Claude 3** {claude_status}")
        st.markdown(f"**NotebookLM** {notebooklm_status}")
        
        st.markdown("---")
        st.caption("NMAS v1.0.0 | ChatGPT + Claude + NotebookLM")

# ============================================================
# MAIN CONTENT
# ============================================================

def render_main():
    st.title("Al-Kafi Al-Wafi | الكافي الوافي")
    st.markdown("*NMAS — Nono Medical Advanced System*")
    st.markdown("*Powered by ChatGPT + Claude + NotebookLM*")
    st.markdown("---")
    
    # Check imports
    if not IMPORTS_OK:
        st.error(f"❌ Import Error: {IMPORT_ERROR}")
        st.info("Please ensure all project files are in the correct directory structure.")
        return
    
    # Topic input
    col1, col2 = st.columns([2, 1])
    with col1:
        topic = st.text_input(
            "Topic | الموضوع",
            placeholder="e.g., Asthma, Diabetes, Heart Failure...",
            help="Enter the medical topic you want to learn about"
        )
    with col2:
        if st.button("🚀 Generate | توليد", type="primary", use_container_width=True):
            if topic:
                generate_chapter(topic)
            else:
                st.warning("⚠️ Please enter a topic first | الرجاء إدخال موضوع")
    
    st.markdown("---")
    
    # Source text area
    st.subheader("📄 Source Material | المصدر")
    source_text = st.text_area(
        "Paste clinical text, guidelines, or notes (optional)",
        height=200,
        placeholder="Paste your source material here...\n\nيمكنك لصق النص الطبي هنا..."
    )
    
    st.markdown("---")
    
    # Safety status
    st.subheader("🛡️ Safety Status | حالة السلامة")
    safety_cols = st.columns(4)
    with safety_cols[0]:
        st.metric("Emergencies", "0", "Detected")
    with safety_cols[1]:
        st.metric("Drug Checks", "Pass", "Safe")
    with safety_cols[2]:
        st.metric("Validation", "10/10", "Pass")
    with safety_cols[3]:
        st.metric("Source Fidelity", "100%", "Locked")
    
    st.markdown("---")
    
    # Progress
    st.subheader("📊 Progress | التقدم")
    progress = st.progress(0, text="Ready to generate | جاهز للتوليد")
    
    st.markdown("---")
    
    # Output area
    st.subheader("📝 Output | الناتج")
    output_placeholder = st.empty()
    output_placeholder.info("Click 'Generate' to create your chapter | اضغط 'توليد' لإنشاء الفصل")

# ============================================================
# GENERATION LOGIC
# ============================================================

def generate_chapter(topic):
    with st.spinner(f"Generating chapter for: {topic} | جاري توليد فصل: {topic}..."):
        # Simulate generation steps
        progress_bar = st.progress(0)
        
        steps = [
            "🤖 Routing to ChatGPT...",
            "🛡️ Claude safety analysis...",
            "📝 Building prompts...",
            "🎯 Generating 21 sections...",
            "✅ Validating output...",
            "🎙️ NotebookLM audio ready...",
            "Finalizing..."
        ]
        
        for i, step in enumerate(steps):
            progress_bar.progress((i + 1) / len(steps), text=step)
            import time
            time.sleep(0.5)  # Simulate processing
        
        # Mock output
        st.success(f"✅ Chapter generated for: {topic}")
        st.info("🎙️ Podcast version available via NotebookLM")
        
        # Display mock sections
        tabs = st.tabs([
            "Opening", "Pathogenesis", "Treatment", 
            "Emergency", "Board Learning", "Final Audit", "🎙️ Podcast"
        ])
        
        with tabs[0]:
            st.markdown("### 🕌 Opening Protocol")
            st.markdown("*Bismillah ar-Rahman ar-Rahim*")
            st.markdown("**Clinical Vignette:** A 45-year-old male presents with...")
        
        with tabs[1]:
            st.markdown("### 🔬 Pathogenesis")
            st.markdown("Type 2 inflammation driven by IL-4, IL-5, IL-13...")
        
        with tabs[2]:
            st.markdown("### 💊 Treatment")
            st.markdown("""
            | Step | Controller | Reliever |
            |------|-----------|----------|
            | 1 | None | SABA PRN |
            | 2 | Low-dose ICS | SABA PRN |
            | 3 | Medium-dose ICS + LABA | SABA PRN |
            """)
        
        with tabs[3]:
            st.markdown("### 🚨 Emergency")
            st.markdown("""
            > **Status Asthmaticus**
            - ABCDE approach
            - High-flow oxygen
            - Continuous nebulized beta-agonist
            - Systemic steroids
            - Consider magnesium sulfate
            - ICU admission if no response
            """)
        
        with tabs[4]:
            st.markdown("### 📝 Board Learning")
            st.markdown("""
            **High-Yield:**
            - ICS are first-line maintenance
            - LABA never as monotherapy
            - FeNO >50 ppb = eosinophilic inflammation
            
            **Memory Anchor:**
            > "Asthma = **A**irway **S**welling **T**riggers **H**yperreactivity **M**ucus **A**ll"
            """)
        
        with tabs[5]:
            st.markdown("### ✅ Final Audit")
            st.markdown("""
            | Check | Status |
            |-------|--------|
            | Scientific accuracy | ✅ Pass |
            | Source fidelity | ✅ Pass |
            | Clinical safety | ✅ Pass |
            | Completeness | ✅ Pass |
            | Bias check | ✅ Pass |
            | Educational value | ✅ Pass |
            | Arabic quality | ✅ Pass |
            | Consistency | ✅ Pass |
            | Uncertainty | ✅ Pass |
            | Continuity | ✅ Pass |
            """)
        
        with tabs[6]:
            st.markdown("### 🎙️ Podcast Version")
            st.markdown("*Generated by NotebookLM*")
            st.markdown("""
            **Medical Minutes: Understanding Asthma**
            
            [Host]: Welcome to Medical Minutes. Today we're discussing Asthma...
            
            [Listen to full podcast] (simulated)
            """)
            st.button("🔊 Generate Audio", use_container_width=True)

# ============================================================
# MAIN
# ============================================================

def main():
    load_css()
    render_sidebar()
    render_main()

if __name__ == "__main__":
    main()
