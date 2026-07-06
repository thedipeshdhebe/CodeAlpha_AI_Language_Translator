from gtts import gTTS
import os
from st_copy_to_clipboard import st_copy_to_clipboard
import streamlit as st
from translator import translate_text, LANGUAGES

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="wide"
)

# -------------------------------
# Custom CSS Styling
# -------------------------------
st.markdown("""
<style>

    /* Overall app background */
    .stApp {
        background: radial-gradient(circle at top left, #1b1f3b 0%, #0e1117 45%);
    }

    /* Hide default streamlit chrome you don't need */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Hero header */
    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(90deg, #7F5AF0, #2CB5E8, #2FE6A5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .hero-sub {
        color: #A0A6B8;
        font-size: 1.05rem;
        margin-top: 0.2rem;
    }
    .hero-badge {
        display: inline-block;
        margin-top: 0.6rem;
        padding: 0.25rem 0.8rem;
        border-radius: 999px;
        background: rgba(127, 90, 240, 0.15);
        border: 1px solid rgba(127, 90, 240, 0.4);
        color: #B7A6FF;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* Card-like container wrapper */
    .card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
    }

    /* Section labels */
    .section-label {
        font-size: 0.85rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        color: #7F5AF0;
        margin-bottom: 0.4rem;
    }

    /* Text areas */
    .stTextArea textarea {
        background-color: #12151f !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        border-radius: 12px !important;
        color: #E6E6EB !important;
        font-size: 1rem !important;
    }

    /* Select boxes */
    div[data-baseweb="select"] > div {
        background-color: #12151f !important;
        border-radius: 10px !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
    }

    /* Primary translate button */
    div.stButton > button {
        border-radius: 12px !important;
        border: none !important;
        font-weight: 700 !important;
        transition: all 0.15s ease-in-out;
    }
    div.stButton > button[kind="primary"], .stButton > button:has(p) {
        background: linear-gradient(90deg, #7F5AF0, #2CB5E8) !important;
        color: white !important;
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 18px rgba(127, 90, 240, 0.35);
    }

    /* Swap button (icon-only, square) */
    .swap-btn button {
        background: rgba(127, 90, 240, 0.15) !important;
        border: 1px solid rgba(127, 90, 240, 0.4) !important;
        color: #B7A6FF !important;
    }

    /* Metrics */
    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 0.6rem 0.8rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #0b0d14;
        border-right: 1px solid rgba(255,255,255,0.06);
    }

    /* Divider */
    hr {
        border-color: rgba(255,255,255,0.08) !important;
    }

</style>
""", unsafe_allow_html=True)

# -------------------------------
# Hero Header
# -------------------------------
st.markdown("""
<div class="hero-title">🌍 AI Language Translator</div>
<div class="hero-sub">Translate instantly between 100+ languages, with voice and history built in.</div>
<div class="hero-badge">⚡ Powered by Google Translate</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

language_names = ["Auto Detect"] + list(LANGUAGES.keys())

# -------------------------------
# Session State
# -------------------------------
if "source_lang" not in st.session_state:
    st.session_state.source_lang = "Auto Detect"

if "target_lang" not in st.session_state:
    st.session_state.target_lang = "english"

if "history" not in st.session_state:
    st.session_state.history = []

if "translated" not in st.session_state:
    st.session_state.translated = ""

# -------------------------------
# Language Selection Card
# -------------------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown('<div class="section-label">Languages</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([5, 1, 5])

with col1:
    source = st.selectbox(
        "Source Language",
        language_names,
        index=language_names.index(st.session_state.source_lang)
    )

with col2:
    st.write("")
    st.write("")
    st.markdown('<div class="swap-btn">', unsafe_allow_html=True)
    if st.button("🔄", use_container_width=True):
        if st.session_state.source_lang != "Auto Detect":
            temp = st.session_state.source_lang
            st.session_state.source_lang = st.session_state.target_lang
            st.session_state.target_lang = temp
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    target = st.selectbox(
        "Target Language",
        language_names,
        index=language_names.index(st.session_state.target_lang)
    )

source = st.session_state.source_lang = source
st.session_state.target_lang = target

st.markdown('</div>', unsafe_allow_html=True)

translated = ""

# -------------------------------
# Input Card
# -------------------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown('<div class="section-label">Enter Text</div>', unsafe_allow_html=True)

text = st.text_area(
    "Enter text",
    height=160,
    placeholder="Type something here...",
    label_visibility="collapsed"
)

st.write("")
translate_clicked = st.button("🌐  Translate", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Translate Action
# -------------------------------
if translate_clicked:

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:

        with st.spinner("Translating..."):

            if source == "Auto Detect":
                src = "auto"
            else:
                src = LANGUAGES[source]

            translated = translate_text(
                text,
                src,
                LANGUAGES[target]
            )

            # Save translation history
            st.session_state.history.insert(0, {
                "source": source,
                "target": target,
                "input": text,
                "output": translated
            })

            # Keep only last 10 translations
            st.session_state.history = st.session_state.history[:10]

        st.session_state.translated = translated

# -------------------------------
# Results (shown whenever a translation exists)
# -------------------------------
if st.session_state.translated:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Result</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Detected", source)

    with col2:
        st.metric("Target", target)

    with col3:
        st.metric("Characters", len(text))

    st.write("")

    st.text_area(
        "Translated Text",
        st.session_state.translated,
        height=160,
        key="translated_text",
        label_visibility="collapsed"
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st_copy_to_clipboard(
            st.session_state.translated,
            "📋 Copy"
        )

    with col2:
        st.download_button(
            "⬇ Download",
            st.session_state.translated,
            file_name="translation.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col3:
        if st.button("🔊 Listen", use_container_width=True):

            tts = gTTS(
                text=st.session_state.translated,
                lang=LANGUAGES[target]
            )

            tts.save("speech.mp3")

            audio_file = open("speech.mp3", "rb")

            st.audio(audio_file.read())

    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Sidebar - History
# -------------------------------
with st.sidebar:

    st.markdown("""
    <div style="display:flex;align-items:center;gap:0.5rem;">
        <span style="font-size:1.6rem;">🌍</span>
        <span style="font-size:1.3rem;font-weight:800;">AI Translator</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown('<div class="section-label">🕒 Translation History</div>', unsafe_allow_html=True)

    if len(st.session_state.history) == 0:
        st.info("No translations yet.")

    else:

        for item in st.session_state.history:

            with st.expander(f"{item['source']} ➜ {item['target']}"):

                st.markdown("**Input:**")
                st.write(item["input"])

                st.markdown("**Translation:**")
                st.write(item["output"])