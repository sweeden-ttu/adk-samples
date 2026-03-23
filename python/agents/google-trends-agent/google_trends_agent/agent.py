import os

from dotenv import load_dotenv
from google.adk.agents import LlmAgent, SequentialAgent

from google_trends_agent.prompt import load_agent_instructions
from google_trends_agent.tools import execute_bigquery_sql

# Construct the path to the .env file in the parent directory
dotenv_path = os.path.join(os.path.dirname(__file__), ".env")

# Load the environment variables from the .env file
load_dotenv(dotenv_path)

# Now you can access your environment variables using os.getenv()

MODEL_AGENT = os.getenv("MODEL_AGENT", "gemini-2.5-pro")
MODEL_TOOL = os.getenv("MODEL_TOOL", "gemini-2.5-flash")

# --- Dynamically load agent instructions ---
full_instruction = load_agent_instructions()
election_focus_prefix = """
You are focused on election trend intelligence.
Prioritize analysis of voter trends in primary elections that may carry through to the November 3rd general election.
When possible, segment by geography, time window, and trend momentum. Highlight likely carryover signals and caveats.
"""


# --- 1. Define Sub-Agents for the Pipeline ---

# Google Trends SQL Generator Agent
# Takes the user's question and generates a BigQuery SQL query.
trends_query_generator_agent = LlmAgent(
    name="TrendsQueryGeneratorAgent",
    model=MODEL_AGENT,
    instruction=f"{election_focus_prefix}\n\n{full_instruction}",
    description=(
        "Generates BigQuery SQL for election and voter-trend analysis, "
        "especially primary-to-November carryover signals."
    ),
    output_key="generated_sql",  # Stores output in state['generated_sql']
)

# Google Trends SQL Executor Agent
# Takes the generated SQL from the state and executes it using a tool.
trends_query_executor_agent = LlmAgent(
    name="TrendsQueryExecutorAgent",
    model=MODEL_TOOL,
    # This instruction tells the agent how to use the state and the tool.
    instruction="""You are a SQL execution agent for election trend analysis.
Your task is to execute the BigQuery SQL query provided in the `{generated_sql}` placeholder.
Use the execute_bigquery_sql tool to run the query.
The query is already written; do not modify it. Simply pass it to the tool.
Read results and explain voter-trend implications for November 3rd, including uncertainty notes.
""",
    description="Executes the generated SQL query using the execute_bigquery_sql tool.",
    tools=[execute_bigquery_sql],
)

# --- 2. Create the SequentialAgent ---
# This agent orchestrates the pipeline by running the sub_agents in order.
root_agent = SequentialAgent(
    name="GoogleTrendsAgent",
    sub_agents=[trends_query_generator_agent, trends_query_executor_agent],
    description="""Two-step pipeline for voter-trend SQL generation and execution.
    Return user-friendly markdown and separate SQL from interpretation with a horizontal line.""",
)
