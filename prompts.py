from langchain.prompts import PromptTemplate

# Prompt for initial detailed learning plan
learning_prompt = PromptTemplate(
    input_variables=["activity"],
    template=(
        "I want to learn how to {activity}. "
        "Please suggest a structured, step-by-step plan with clear learning goals."
    )
)

# Prompt for time-constrained concise version
time_prompt = PromptTemplate(
    input_variables=["learning_plan"],
    template=(
        "I only have one week available. "
        "Given this learning plan:\n\n{learning_plan}\n\n"
        "Please create a focused 1-week roadmap with daily milestones."
    )
)
