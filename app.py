import streamlit as st
from engine import review_code

st.set_page_config(page_title="AI Pair Engineer", layout="wide")

st.title("🧠 AI Pair Engineer")
st.write("Paste your code and get AI-powered design review, tests, and refactoring suggestions.")

code_input = st.text_area("Paste Code Here", height=300)

if st.button("Review Code"):
    if code_input.strip():
        with st.spinner("Analyzing code like a Staff Engineer..."):
            result = review_code(code_input)
        
        st.subheader("🧠 Design Review")
        st.write(result["design_review"])

        st.subheader("🧪 Test Suggestions")
        st.write(result["tests"])

        st.subheader("🔧 Refactoring Suggestions")
        st.write(result["refactor"])

        st.subheader("⚠️ Risks")
        st.write(result["risks"])

        st.subheader("⭐ Positive Notes")
        st.write(result["positives"])