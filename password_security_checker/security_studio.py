from pathlib import Path
import re
import sys
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from analyzer import analyze_password
from coach import explain_findings

st.set_page_config(page_title="Security Studio", layout="wide")
st.title("Password & Credential Security Checker")
st.caption("Strength & Pattern Analyzer + Groq Security Coach")

sample_input = st.text_input(
    "Enter a test password to analyze",
    type="password",
    help="Use a sample or test string rather than a real personal password.",
)

if sample_input:
    result = analyze_password(sample_input)

    col1, col2 = st.columns(2)
    col1.metric("Strength Rating", result["rating"])
    col2.metric("Score", f"{result['score']} / 6")

    st.subheader("Analysis Findings")
    for item in result["issues"]:
        st.write(f"- {item}")

    char_classes = []
    if re.search(r"[a-z]", sample_input):
        char_classes.append("lowercase")
    if re.search(r"[A-Z]", sample_input):
        char_classes.append("uppercase")
    if re.search(r"\d", sample_input):
        char_classes.append("digits")
    if re.search(r"[^a-zA-Z0-9]", sample_input):
        char_classes.append("symbols")

    st.divider()
    if st.button("Ask Groq Security Coach"):
        with st.spinner("Asking Groq Security Coach..."):
            try:
                explanation = explain_findings(result, len(sample_input), char_classes)
                st.subheader("Security Coach Explanation")
                st.markdown(explanation)
            except Exception as exc:
                st.error(str(exc))