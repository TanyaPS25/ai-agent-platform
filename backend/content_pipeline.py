import os
import requests
from crewai import Agent, Task, Crew
from crewai.llm import LLM
from crewai.tools import tool
from duckduckgo_search import DDGS
from dotenv import load_dotenv

load_dotenv()

# ---- Web Search Tool ----
@tool("Web Search")
def web_search(query: str) -> str:
    """Search the web for current information about a topic."""
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
        output = ""
        for r in results:
            output += f"Title: {r['title']}\n"
            output += f"Summary: {r['body']}\n\n"
        return output if output else "No results found."


# ====================================================
# OLD 3-AGENT PIPELINE (kept for backward compatibility)
# ====================================================
def run_content_pipeline(topic: str, llm: LLM):

    researcher = Agent(
        role="Content Researcher",
        goal=f"Research the latest information about {topic} using web search",
        backstory="An expert researcher who finds the most current facts about any topic.",
        llm=llm,
        verbose=False
    )

    writer = Agent(
        role="Blog Writer",
        goal=f"Write an engaging blog post about {topic}",
        backstory="A professional writer who creates clear, engaging blog content.",
        llm=llm,
        verbose=False
    )

    seo_agent = Agent(
        role="SEO Specialist",
        goal=f"Optimize the blog post about {topic} for search engines",
        backstory="An SEO expert who improves content to rank higher on Google.",
        llm=llm,
        verbose=False
    )

    research_task = Task(
        description=f"Search the web for the latest information about {topic}. Find 5 current facts.",
        expected_output="A bullet point list of 5 current facts found from web search.",
        agent=researcher
    )

    write_task = Task(
        description=f"Using the research provided, write a 3 paragraph blog post about {topic}.",
        expected_output="A well written 3 paragraph blog post.",
        agent=writer,
        context=[research_task]
    )

    seo_task = Task(
        description=f"Take the blog post and improve it for SEO. Add title, meta description and keywords for {topic}.",
        expected_output="Full blog post with SEO title, meta description and keywords.",
        agent=seo_agent,
        context=[write_task]
    )

    crew = Crew(
        agents=[researcher, writer, seo_agent],
        tasks=[research_task, write_task, seo_task],
        verbose=False
    )

    result = crew.kickoff()
    return str(result)


# ====================================================
# NEW FULL 6-AGENT PIPELINE (as per document)
# Research → Strategy → Writer → Editor → SEO → Publishing
# ====================================================
def run_full_pipeline(topic: str, llm: LLM, publish: bool = True):

    # ---- Agent 1: Research Agent ----
    researcher = Agent(
        role="Content Research Specialist",
        goal=f"Find trending content topics and gather key facts about {topic}",
        backstory="An expert in research and competitor analysis who finds the most current and relevant information.",
        llm=llm,
        verbose=False
    )

    # ---- Agent 2: Strategy Agent ----
    strategy_agent = Agent(
        role="Content Strategy Consultant",
        goal=f"Create a content strategy and outline for a blog post about {topic}",
        backstory="A senior content strategist who plans high-performing content with clear structure and angles.",
        llm=llm,
        verbose=False
    )

    # ---- Agent 3: Writer Agent ----
    writer = Agent(
        role="Professional Blog Writer",
        goal=f"Write a full engaging blog post about {topic} based on the strategy",
        backstory="A professional writer who creates clear, compelling blog content that keeps readers engaged.",
        llm=llm,
        verbose=False
    )

    # ---- Agent 4: Editor Agent ----
    editor = Agent(
        role="Professional Content Editor",
        goal="Edit and improve the blog post for clarity, grammar, and flow",
        backstory="A senior editor with an eye for detail who improves content quality and readability.",
        llm=llm,
        verbose=False
    )

    # ---- Agent 5: SEO Agent ----
    seo_agent = Agent(
        role="SEO Specialist",
        goal=f"Optimize the blog post about {topic} for search engines",
        backstory="An SEO expert who improves content structure and keywords to rank higher on Google.",
        llm=llm,
        verbose=False
    )

    # ---- Agent 6: Publishing Agent ----
    publishing_agent = Agent(
        role="Content Publishing Specialist",
        goal="Prepare the final content for publishing with proper formatting",
        backstory="A publishing specialist who formats and prepares content for online platforms.",
        llm=llm,
        verbose=False
    )

    # ---- Task 1: Research ----
    research_task = Task(
        description=f"Search the web and research the topic: {topic}. Find 5 key facts, trends, and insights. Include relevant statistics if available.",
        expected_output="A detailed bullet point list of 5 key facts, trends and insights about the topic with sources.",
        agent=researcher
    )

    # ---- Task 2: Strategy ----
    strategy_task = Task(
        description=f"Based on the research, create a content strategy for a blog post about {topic}. Define the target audience, content angle, key messages, and a structured outline with headings.",
        expected_output="A content strategy document with target audience, content angle, key messages, and a detailed blog post outline.",
        agent=strategy_agent,
        context=[research_task]
    )

    # ---- Task 3: Write ----
    write_task = Task(
        description=f"Using the strategy and research, write a full blog post about {topic}. Follow the outline provided. Write at least 4 paragraphs with an introduction, body sections, and conclusion.",
        expected_output="A complete, well-written blog post with introduction, multiple body paragraphs, and conclusion.",
        agent=writer,
        context=[research_task, strategy_task]
    )

    # ---- Task 4: Edit ----
    edit_task = Task(
        description="Review and edit the blog post for grammar, clarity, flow, and engagement. Improve sentence structure, remove redundancy, and ensure the content reads naturally.",
        expected_output="A polished, edited version of the blog post with improved clarity and flow.",
        agent=editor,
        context=[write_task]
    )

    # ---- Task 5: SEO ----
    seo_task = Task(
        description=f"Optimize the edited blog post for SEO. Add: 1) An SEO-optimized title, 2) A meta description under 160 characters, 3) 5-8 relevant keywords, 4) Proper heading structure. Topic: {topic}",
        expected_output="The full blog post with SEO title, meta description, keywords list, and optimized headings.",
        agent=seo_agent,
        context=[edit_task]
    )

    # ---- Task 6: Publishing Preparation ----
    publish_task = Task(
        description=f"Take the SEO-optimized blog post and prepare it for publishing on dev.to. Format it properly in Markdown with: proper headings using ##, bullet points where needed, bold key terms, and a clean readable structure. The topic is: {topic}",
        expected_output="A fully formatted Markdown blog post ready for publishing, with proper headings, formatting, and structure.",
        agent=publishing_agent,
        context=[seo_task]
    )

    # ---- Run Full Crew ----
    crew = Crew(
        agents=[researcher, strategy_agent, writer, editor, seo_agent, publishing_agent],
        tasks=[research_task, strategy_task, write_task, edit_task, seo_task, publish_task],
        verbose=False
    )

    result = crew.kickoff()
    final_content = str(result)

    # ---- Publish to dev.to ----
    publish_result = {}
    if publish:
        publish_result = publish_to_devto(topic, final_content)

    return {
        "topic": topic,
        "content": final_content,
        "publish_result": publish_result
    }


# ====================================================
# PUBLISHING FUNCTION — Posts to dev.to
# ====================================================
def publish_to_devto(topic: str, content: str):
    """Publishes the generated blog post to dev.to"""

    api_key = os.getenv("DEV_TO_API_KEY")

    if not api_key:
        return {
            "success": False,
            "error": "DEV_TO_API_KEY not found in .env file"
        }

    url = "https://dev.to/api/articles"

    headers = {
        "api-key": api_key,
        "Content-Type": "application/json"
    }

    # Clean up title from content
    title = f"{topic.title()} — AI Generated Blog Post"

    data = {
        "article": {
            "title": title,
            "body_markdown": content,
            "published": True,
            "tags": ["ai", "automation", "technology"]
        }
    }

    try:
        response = requests.post(url, json=data, headers=headers)

        if response.status_code == 201:
            post_data = response.json()
            return {
                "success": True,
                "post_url": post_data.get("url", ""),
                "post_id": post_data.get("id", ""),
                "title": post_data.get("title", ""),
                "message": "Successfully published to dev.to!"
            }
        else:
            return {
                "success": False,
                "error": f"Failed to publish: {response.status_code} — {response.text}"
            }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
