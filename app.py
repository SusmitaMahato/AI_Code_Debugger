import streamlit as st
from analyzer.ast_parser import analyze_code
from analyzer.rules import run_rules
from llm.fixer import get_fix
from llm.explainer import simplify_explanation
from utils.formatter import format_issues

st.set_page_config(page_title="AI Code Debugger")

st.title("AI Code Debugger")

code = st.text_area("Paste your Python code here:", height=300)

eli5 = st.checkbox("Explain like I'm 5")

if st.button("Analyze Code"):

    if not code.strip():
        st.warning("Please enter some code.")
        st.stop()

    result = analyze_code(code)

    if result["status"] == "error":
        st.error(f"Syntax Error (Line {result['error']['line']}): {result['error']['message']}")
    else:
        st.success("No syntax errors")

        issues = run_rules(result["tree"])
        st.subheader("Issues Found")
        st.code(format_issues(issues))

        try:
            fix = get_fix(code, issues)
        except Exception as e:
            st.error(f"AI Error: {str(e)}")
            st.stop()

        fixed_code = fix.get("fixed_code", code)
        explanation = fix.get("explanation", "No explanation available")

        st.subheader("Fixed Code")
        st.code(fixed_code, language="python")

        if eli5:
            explanation = simplify_explanation(explanation)

        st.subheader("Explanation")
        st.write(explanation)