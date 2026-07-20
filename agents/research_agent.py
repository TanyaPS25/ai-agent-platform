import os

os.environ["OPENAI_API_KEY"] = "NA"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

from crewai import Agent, Task, Crew
from crewai.llm import LLM

# Force Groq LLM using CrewAI's built-in LLM class
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.environ["GROQ_API_KEY"]
)

# Create agent
research_agent = Agent(
    role="Research Specialist",
    goal="Explain Artificial Intelligence simply",
    backstory="An expert researcher who explains AI concepts clearly.",
    llm=llm,
    verbose=True
)

# Create task
research_task = Task(
    description="Explain what Artificial Intelligence is in simple terms.",
    expected_output="A short paragraph explaining AI.",
    agent=research_agent
)

# Run crew
crew = Crew(
    agents=[research_agent],
    tasks=[research_task],
    verbose=True
)

result = crew.kickoff()
print("==== FINAL RESULT ====")
print(result)