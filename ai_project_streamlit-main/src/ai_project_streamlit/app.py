import streamlit as st
import pandas as pd
import os
from datetime import datetime
from src.ai_project_streamlit.ai_classifier import classify_proverb

# Constants
DATA_FILE = "data/proverbs.csv"
os.makedirs("data", exist_ok=True)

# Load existing proverbs
def load_proverbs():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    else:
        return pd.DataFrame(columns=["Proverb", "Meaning", "Context", "Category", "Timestamp"])

# Save new proverb
def save_proverb(proverb, meaning, context):
    df = load_proverbs()
    text_for_classification = proverb + " " + meaning
    category = classify_proverb(text_for_classification)
    new_entry = {
        "Proverb": proverb.strip(),
        "Meaning": meaning.strip(),
        "Context": context.strip(),
        "Category": category,
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    df = pd.concat([pd.DataFrame([new_entry]), df], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

# Streamlit Page Config
st.set_page_config(
    page_title="తెలుగు సామెతల ఖజానా",
    page_icon="📜",
    layout="centered"
)

# Title & Intro
st.title("📜 తెలుగు సామెతల ఖజానా")
st.markdown("### మీకు తెలిసిన సామెతను పంచుకోండి ✍️")
st.markdown("వెనుక తరాల నుంచి ముందుకు, మనం భద్రపరిద్దాం మన తెలుగు జ్ఞానం.")
st.markdown("<hr style='border:1px solid #555'>", unsafe_allow_html=True)

# Form UI
# Initialize session state
if "proverb_input" not in st.session_state:
    st.session_state["proverb_input"] = ""
if "meaning_input" not in st.session_state:
    st.session_state["meaning_input"] = ""
if "context_input" not in st.session_state:
    st.session_state["context_input"] = ""

# Form UI
with st.form("proverb_form"):
    st.subheader("📥 కొత్త సామెతను జత చేయండి")

    # Row 1: Proverb and Meaning with same height
    col1, col2 = st.columns(2)
    with col1:
        proverb = st.text_area("**సామెత (Proverb)**", max_chars=100, height=100, key="proverb_input")
    with col2:
        meaning = st.text_area("**భావం (Meaning)**", max_chars=300, height=100, key="meaning_input")

    # Row 2: Context (full width)
    context = st.text_input("**సందర్భం (Context / Usage Example – Optional)**", max_chars=150, key="context_input")

    # Row 3: Center-aligned styled button
    # Add spacing if needed
    st.markdown("")

    # Center the real Streamlit submit button using columns
    centered_button = st.columns([2, 3, 2])
    with centered_button[1]:
        submitted = st.form_submit_button("✅ సామెతను జత చేయండి")

    if submitted:
        if proverb and meaning:
            save_proverb(proverb, meaning, context)
            st.success("ధన్యవాదాలు! మీ సామెత జత చేయబడింది.")
            st.balloons()

            # Clear the form
            st.session_state["proverb_input"] = ""
            st.session_state["meaning_input"] = ""
            st.session_state["context_input"] = ""

            st.rerun()
        else:
            st.error("దయచేసి సామెత మరియు భావం రెండూ నమోదు చేయండి.")


            
# Gallery Section
df = load_proverbs()

st.subheader("🗂️ సామెతల గ్యాలరీ")
st.markdown(f"🔢 ఇప్పటివరకు మొత్తం **{len(df)}** సామెతలు జత చేయబడ్డాయి.")

if df.empty:
    st.info("ఇప్పటి వరకు ఎలాంటి సామెతలు జత చేయలేదు.")
else:
    for _, row in df.iterrows():
        st.markdown(f"""
        <div style='border: 1px solid #444; padding: 10px; border-radius: 10px; margin-bottom: 10px; background-color: #0e1117;'>
            <h5>📝 {row['Proverb']}</h5>
            <b>భావం:</b> {row['Meaning']}<br>
            <i>సందర్భం:</i> {row['Context'] or "—"}<br>
            <span style='color:#bbb;'>🏷️ శ్రేణి: {row['Category']}</span><br>
            <span style='font-size: 0.8em; color: gray;'>🕒 {row['Timestamp']}</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<center><small>© తెలుగు సామెతల ఖజానా – viswam.ai</small></center>", unsafe_allow_html=True)
