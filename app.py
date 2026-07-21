import streamlit as st

st.set_page_config(
    page_title="PROMPT LAB",
    layout="wide"
)

st.title("PROMPT LAB")
st.subheader("AI Prompt Quality Evaluator")

# FRAMEWORK EXPLANATION
st.markdown("""
## Enterprise Prompting Framework — RCTCF

| Component | Meaning | Example |
|---|---|---|
| **Role** | Define AI expertise | "Act as a data analyst..." |
| **Context** | Business situation | "Our sales dropped 15% last quarter..." |
| **Task** | What AI should do | "Analyze the root causes..." |
| **Constraints** | Limits & focus areas | "Focus only on digital channels..." |
| **Format** | Output structure | "Present as a table with columns..." |
""")

st.divider()

# USER INPUT
st.subheader("Enter Your Prompt")

prompt = st.text_area(
    "Write your AI prompt using the RCTCF framework",
    height=300,
    placeholder="""Example:

Role:
Act as a financial analyst.

Context:
Our department overspent budget by 12% this quarter.

Task:
Identify spending categories causing the overrun.

Constraints:
Focus on discretionary expenses only.

Format:
Category | Amount | Recommendation
"""
)

# EVALUATION
if st.button("Evaluate Prompt", type="primary"):

    if not prompt.strip():
        st.error("Please enter a prompt to evaluate.")
    else:
        score = 0
        feedback = []
        detected = []
        p = prompt.lower()

        # Check each component
        if "role:" in p or "act as" in p:
            score += 20
            detected.append("✅ Role defined")
        else:
            feedback.append("❌ Missing Role — Define what expertise the AI should assume")

        if "context:" in p or "background:" in p or "situation:" in p:
            score += 20
            detected.append("✅ Context provided")
        else:
            feedback.append("❌ Missing Context — Describe the business situation or problem")

        if "task:" in p or "analyze" in p or "identify" in p or "create" in p or "generate" in p:
            score += 20
            detected.append("✅ Task specified")
        else:
            feedback.append("❌ Missing Task — State what you want the AI to do")

        if "constraints:" in p or "focus on" in p or "limit" in p or "only" in p or "exclude" in p:
            score += 20
            detected.append("✅ Constraints included")
        else:
            feedback.append("❌ Missing Constraints — Add boundaries or focus areas")

        if "format:" in p or "table" in p or "list" in p or "bullet" in p or "|" in p:
            score += 20
            detected.append("✅ Format specified")
        else:
            feedback.append("❌ Missing Format — Define how output should be structured")

        # Display results
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Prompt Quality Score", f"{score}/100")

            if score == 100:
                st.success("Excellent — Fully RCTCF compliant prompt")
            elif score >= 80:
                st.warning("Good prompt — minor improvements needed")
            elif score >= 60:
                st.warning("Fair prompt — several components missing")
            else:
                st.error("Weak prompt — needs significant improvement")

        with col2:
            st.subheader("Components Detected")
            for d in detected:
                st.write(d)

        st.divider()

        # Gap Analysis
        if feedback:
            st.subheader("Gap Analysis")
            for f in feedback:
                st.write(f)

        # Improvement Suggestions
        st.subheader("Improvement Suggestions")

        suggestions = []

        if "role:" not in p and "act as" not in p:
            suggestions.append("**Role:** Start with 'Act as a [specific expert]...' to set AI expertise")

        if "context:" not in p and "background:" not in p and "situation:" not in p:
            suggestions.append("**Context:** Add 'Context:' section describing your business situation with relevant data points")

        if "task:" not in p and "analyze" not in p and "identify" not in p:
            suggestions.append("**Task:** Clearly state what action you want — analyze, identify, create, compare, etc.")

        if "constraints:" not in p and "focus on" not in p and "only" not in p:
            suggestions.append("**Constraints:** Add boundaries like 'Focus only on...' or 'Exclude...' to narrow scope")

        if "format:" not in p and "table" not in p and "|" not in p:
            suggestions.append("**Format:** Specify output structure — table, bullet points, numbered list, specific columns")

        if suggestions:
            for s in suggestions:
                st.write(s)
        else:
            st.success("Your prompt covers all RCTCF components.")

        # Example improved prompt
        if score < 100:
            st.divider()
            st.subheader("Template for Improvement")
            st.code("""Role:
Act as a [specific expert/consultant].

Context:
[Describe the business situation, include relevant data or metrics].

Task:
[State clearly what you want the AI to do].

Constraints:
[Define focus areas, limitations, or exclusions].

Format:
[Specify output structure — table columns, list format, etc.]
""")
