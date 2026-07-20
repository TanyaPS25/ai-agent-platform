import os
import sys
import secrets
from datetime import datetime

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
if BACKEND_DIR not in sys.path:
    sys.path.append(BACKEND_DIR)

os.environ["OPENAI_API_KEY"] = "NA"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

from fastapi import FastAPI, Depends, HTTPException, Header
from pydantic import BaseModel
from sqlalchemy.orm import Session
from crewai import Agent, Task, Crew
from crewai.llm import LLM
from database import AgentResult, Client, get_db, init_db
from content_pipeline import run_content_pipeline
from knowledge_base import add_document, search_knowledge
from agents_library import run_marketing_agent, run_customer_support_agent, run_strategy_agent, run_editor_agent

app = FastAPI(title="AI Agent Platform", version="2.0")
init_db()

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.environ["GROQ_API_KEY"]
)

# ---- Request Models ----
class AgentRequest(BaseModel):
    topic: str

class ClientCreate(BaseModel):
    name: str

# ---- Helper: verify client API key ----
def get_current_client(x_api_key: str = Header(...), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.api_key == x_api_key).first()
    if not client:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return client

# ---- Routes ----
@app.get("/")
def home():
    return {"message": "AI Agent Platform v2.0", "status": "healthy"}

# ---- Create a new client ----
@app.post("/clients/register")
def register_client(data: ClientCreate, db: Session = Depends(get_db)):
    api_key = secrets.token_hex(16)  # generates random API key
    client = Client(name=data.name, api_key=api_key)
    db.add(client)
    db.commit()
    return {
        "message": f"Client '{data.name}' registered!",
        "api_key": api_key  # save this key!
    }

# ---- Run research agent (requires API key) ----
@app.post("/run-research-agent")
def run_research_agent(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    agent = Agent(
        role="Research Specialist",
        goal=f"Research and explain {request.topic} clearly",
        backstory="An expert researcher who explains topics simply.",
        llm=llm,
        verbose=False
    )
    task = Task(
        description=f"Explain {request.topic} in simple terms.",
        expected_output="A clear simple paragraph.",
        agent=agent
    )
    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    result = str(crew.kickoff())

    db_record = AgentResult(
        client_id=client.id,
        topic=request.topic,
        result=result
    )
    db.add(db_record)
    db.commit()

    return {"client": client.name, "topic": request.topic, "result": result}

# ---- Run content pipeline (requires API key) ----
@app.post("/run-content-pipeline")
def run_pipeline(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    result = run_content_pipeline(request.topic, llm)

    db_record = AgentResult(
        client_id=client.id,
        topic=request.topic,
        result=result
    )
    db.add(db_record)
    db.commit()

    return {"client": client.name, "topic": request.topic, "result": result}

# ---- Get client's own history only ----
@app.get("/history")
def get_history(
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    results = db.query(AgentResult).filter(
        AgentResult.client_id == client.id
    ).order_by(AgentResult.created_at.desc()).all()

    return [
        {
            "id": r.id,
            "topic": r.topic,
            "result": r.result,
            "created_at": str(r.created_at)
        }
        for r in results
    ]
    # ---- Upload document to knowledge base ----
class DocumentUpload(BaseModel):
    doc_id: str
    text: str

@app.post("/knowledge/upload")
def upload_document(
    data: DocumentUpload,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    add_document(client.id, data.doc_id, data.text)
    return {
        "message": f"Document '{data.doc_id}' added to knowledge base!",
        "client": client.name
    }

# ---- Search knowledge base ----
class KnowledgeQuery(BaseModel):
    query: str

@app.post("/knowledge/search")
def search_knowledge_base(
    data: KnowledgeQuery,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    results = search_knowledge(client.id, data.query)
    return {
        "query": data.query,
        "results": results,
        "client": client.name
    }

# ---- Ask agent using knowledge base ----
@app.post("/ask-knowledge-agent")
def ask_knowledge_agent(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    # Search knowledge base first
    knowledge = search_knowledge(client.id, request.topic)

    # Create agent with knowledge context
    agent = Agent(
        role="Knowledge Assistant",
        goal=f"Answer questions using the provided company knowledge",
        backstory=f"You are an expert assistant with access to company documents. Here is the relevant knowledge: {knowledge}",
        llm=llm,
        verbose=False
    )

    task = Task(
        description=f"Answer this question using the company knowledge: {request.topic}",
        expected_output="A clear answer based on the company's documents.",
        agent=agent
    )

    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    result = str(crew.kickoff())

    db_record = AgentResult(
        client_id=client.id,
        topic=request.topic,
        result=result
    )
    db.add(db_record)
    db.commit()

    return {
        "client": client.name,
        "question": request.topic,
        "answer": result
    }
# ---- Marketing Agent ----
@app.post("/run-marketing-agent")
def run_marketing(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    result = run_marketing_agent(request.topic, llm)
    db_record = AgentResult(client_id=client.id, topic=request.topic, result=result)
    db.add(db_record)
    db.commit()
    return {"client": client.name, "topic": request.topic, "result": result}

# ---- Customer Support Agent ----
@app.post("/run-support-agent")
def run_support(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    result = run_customer_support_agent(request.topic, llm)
    db_record = AgentResult(client_id=client.id, topic=request.topic, result=result)
    db.add(db_record)
    db.commit()
    return {"client": client.name, "question": request.topic, "result": result}

# ---- Strategy Agent ----
@app.post("/run-strategy-agent")
def run_strategy(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    result = run_strategy_agent(request.topic, llm)
    db_record = AgentResult(client_id=client.id, topic=request.topic, result=result)
    db.add(db_record)
    db.commit()
    return {"client": client.name, "topic": request.topic, "result": result}

# ---- Editor Agent ----
@app.post("/run-editor-agent")
def run_editor(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    result = run_editor_agent(request.topic, llm)
    db_record = AgentResult(client_id=client.id, topic=request.topic, result=result)
    db.add(db_record)
    db.commit()
    return {"client": client.name, "content": request.topic, "result": result}
# ---- Monitoring ----
@app.get("/monitoring")
def get_monitoring(db: Session = Depends(get_db)):
    from sqlalchemy import func
    
    total_runs = db.query(AgentResult).count()
    
    today = datetime.utcnow().date()
    today_runs = db.query(AgentResult).filter(
        func.date(AgentResult.created_at) == today
    ).count()
    
    total_clients = db.query(Client).count()
    
    top_topics = db.query(
        AgentResult.topic,
        func.count(AgentResult.topic).label('count')
    ).group_by(AgentResult.topic).order_by(
        func.count(AgentResult.topic).desc()
    ).limit(5).all()
    
    client_usage = db.query(
        Client.name,
        func.count(AgentResult.id).label('count')
    ).join(AgentResult, Client.id == AgentResult.client_id
    ).group_by(Client.name).order_by(
        func.count(AgentResult.id).desc()
    ).all()
    
    return {
        "total_runs": total_runs,
        "today_runs": today_runs,
        "total_clients": total_clients,
        "top_topics": [{"topic": t.topic, "count": t.count} for t in top_topics],
        "client_usage": [{"client": c.name, "count": c.count} for c in client_usage]
    }
# ---- Full 6-Agent Pipeline with Publishing ----
@app.post("/run-full-pipeline")
def run_full_pipeline_endpoint(
    request: AgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    from content_pipeline import run_full_pipeline
    result = run_full_pipeline(request.topic, llm, publish=True)

    db_record = AgentResult(
        client_id=client.id,
        topic=request.topic,
        result=result["content"]
    )
    db.add(db_record)
    db.commit()

    return {
        "client": client.name,
        "topic": request.topic,
        "content": result["content"],
        "publish_result": result["publish_result"]
    }
# ---- Custom Agent ----
class CustomAgentRequest(BaseModel):
    agent_name: str
    agent_role: str
    agent_goal: str
    backstory: str
    task: str

@app.post("/run-custom-agent")
def run_custom_agent(
    request: CustomAgentRequest,
    db: Session = Depends(get_db),
    client: Client = Depends(get_current_client)
):
    agent = Agent(
        role=request.agent_role,
        goal=request.agent_goal,
        backstory=request.backstory,
        llm=llm,
        verbose=False
    )
    task = Task(
        description=request.task,
        expected_output="A detailed, helpful response.",
        agent=agent
    )
    crew = Crew(agents=[agent], tasks=[task], verbose=False)
    result = str(crew.kickoff())

    db_record = AgentResult(
        client_id=client.id,
        topic=request.agent_name,
        result=result
    )
    db.add(db_record)
    db.commit()

    return {
        "client": client.name,
        "agent_name": request.agent_name,
        "result": result
    }