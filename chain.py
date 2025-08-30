from langchain_openai import ChatOpenAI
from langchain.schema import StrOutputParser
from prompts import learning_prompt, time_prompt
from utils import pretty_print_stage

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Sequential chain with debug-friendly structure
seq_chain = (
    {"learning_plan": learning_prompt | llm | StrOutputParser()}
    | time_prompt
    | llm
    | StrOutputParser()
)

def run_chain(activity: str, debug: bool = False):
    """Run the full sequential chain with optional debug output."""
    # Step 1: Run only the first stage
    learning_plan = (learning_prompt | llm | StrOutputParser()).invoke({"activity": activity})
    if debug:
        pretty_print_stage("Generated Learning Plan", learning_plan)

    # Step 2: Pass into time_prompt
    concise_plan = (
        time_prompt | llm | StrOutputParser()
    ).invoke({"learning_plan": learning_plan})

    if debug:
        pretty_print_stage("Final 1-Week Plan", concise_plan)

    return concise_plan
