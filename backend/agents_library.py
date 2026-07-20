import os
from crewai import Agent, Task, Crew
from crewai.llm import LLM

def run_marketing_agent(topic: str, llm: LLM):
    agent = Agent(
        role="Marketing Specialist",
        goal=f"Create a compelling marketing campaign for {topic}",
        backstory="An expert digital marketer who creates viral campaigns.",
        llm=llm,
        verbose=False
    )
    task = Task(
        description=f"Create a full marketing campaign for {topic} including: tagline, target audience, social media posts, and email subject lines.",
        expected_output="A complete marketing campaign with tagline, audience, 3 social posts, and 3 email subjects.",
        agent=agent
    )
    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    return str(crew.kickoff())

def run_customer_support_agent(question: str, llm: LLM):
    agent = Agent(
        role="Customer Support Specialist",
        goal=f"Help customers by answering their questions professionally",
        backstory="A friendly and knowledgeable customer support expert.",
        llm=llm,
        verbose=False
    )
    task = Task(
        description=f"Answer this customer question professionally: {question}",
        expected_output="A helpful, friendly and professional customer support response.",
        agent=agent
    )
    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    return str(crew.kickoff())

def run_strategy_agent(topic: str, llm: LLM):
    agent = Agent(
        role="Business Strategy Consultant",
        goal=f"Create a business strategy for {topic}",
        backstory="A senior business consultant with expertise in growth strategy.",
        llm=llm,
        verbose=False
    )
    task = Task(
        description=f"Create a business strategy for {topic} including goals, opportunities, risks and action plan.",
        expected_output="A complete business strategy with goals, opportunities, risks and 5 action steps.",
        agent=agent
    )
    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    return str(crew.kickoff())

def run_editor_agent(content: str, llm: LLM):
    agent = Agent(
        role="Professional Editor",
        goal="Edit and improve the provided content",
        backstory="A professional editor who improves clarity, grammar and flow.",
        llm=llm,
        verbose=False
    )
    task = Task(
        description=f"Edit and improve this content: {content}",
        expected_output="An improved, polished version of the content.",
        agent=agent
    )
    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    return str(crew.kickoff())