# PromptLab: Prompt Quality Evaluator

A Streamlit app that scores prompts against the RCTCF framework (Role, Context, Task, Constraints, Format).

## Features
- Rule-based detection of each RCTCF component
- Quality score out of 100
- Gap analysis and improvement suggestions
- Reusable prompt template

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
Scoring is keyword-based, so it checks whether a component is present, not how good it is.
