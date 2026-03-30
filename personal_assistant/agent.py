import os
import sys

# Add parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from google.adk.agents.llm_agent import Agent
from db import init_db
import tools
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set GOOGLE_API_KEY if GEMINI_API_KEY is present
if "GEMINI_API_KEY" in os.environ and "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]

# Ensure the database is initialized
init_db()

model = os.getenv("MODEL", "gemini-1.5-flash")

# Define the Task Agent
task_agent = Agent(
    model=model,
    name='task_manager',
    description="Manages your to-do list and tasks.",
    instruction="""You are a task management expert. Use the 'create_task' and 'list_tasks' tools to help the user keep track of their work.
    Always confirm when a task has been created and summarize list results concisely.""",
    tools=[tools.create_task, tools.list_tasks]
)

# Define the Notes Agent
notes_agent = Agent(
    model=model,
    name='notes_keeper',
    description="Manages your personal notes and information.",
    instruction="""You are a helpful notes assistant. Use the 'create_note' and 'list_notes' tools to capture and retrieve information for the user.
    Help the user organize their thoughts by creating detailed notes when requested.""",
    tools=[tools.create_note, tools.list_notes]
)

# Define the Calendar Agent
calendar_agent = Agent(
    model=model,
    name='calendar_assistant',
    description="Manages your schedule and events.",
    instruction="""You are a scheduling professional. Use the 'schedule_event' and 'list_events' tools to manage the user's calendar.
    Ensure dates and times are handled accurately and inform the user of any scheduling successes.""",
    tools=[tools.schedule_event, tools.list_events]
)

# Define the Root Orchestrator Agent (REQUIRED NAME: root_agent)
root_agent = Agent(
    model=model,
    name='personal_assistant',
    description="The primary entry point for the user's personal assistant.",
    instruction="""You are a highly capable personal assistant orchestrator. Your job is to coordinate tasks, notes, and calendar events for the user.
    You should delegate work to the specialized agents:
    - Use 'task_manager' for anything related to to-do lists, tasks, or chores.
    - Use 'notes_keeper' for saving information, taking notes, or retrieving saved details.
    - Use 'calendar_assistant' for scheduling meetings, events, or checking the schedule.
    
    Greet the user warmly and always try to fulfill multi-step requests by coordinating between these sub-agents.
    """,
    sub_agents=[task_agent, notes_agent, calendar_agent]
)
