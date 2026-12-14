
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path
from datetime import datetime, timezone
import json
import uuid
import subprocess
import sys
from fastapi.responses import HTMLResponse

from knowledge_brain import search_knowledge

app = FastAPI(
    title="AI Tech Consultant - Knowledge Brain",
    description="Knowledge Brain API with Human Escalation"
)
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>AI Tech Consultant</title>
            <style>
                body {
                    font-family: Arial;
                    text-align: center;
                    padding: 60px;
                    background-color: #f4f7fb;
                }
                .container {
                    background: white;
                    padding: 35px;
                    border-radius: 12px;
                    max-width: 600px;
                    margin: auto;
                }
                a {
                    display: inline-block;
                    padding: 12px 20px;
                    background: #2563eb;
                    color: white;
                    text-decoration: none;
                    border-radius: 6px;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>AI Tech Consultant</h1>
                <h3>Knowledge Brain API</h3>
                <p>Your AI Tech Consultant application is running successfully!</p>
                <p>Status: Healthy</p>
                <a href="/docs">Explore API Documentation</a>
            </div>
        </body>
    </html>
    """

# File to store escalation records
ESCALATION_FILE = Path("escalations.json")


# Request models
class QuestionRequest(BaseModel):
    question: str


class EscalationRequest(BaseModel):
    question: str
    reason: str = "Insufficient information found"


class ResolveRequest(BaseModel):
    expert_answer: str


# Read escalation records
def load_escalations():
    if not ESCALATION_FILE.exists():
        return []

    with open(ESCALATION_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Save escalation records
def save_escalations(records):
    with open(ESCALATION_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


# Create a new escalation
def create_escalation(question, reason):
    records = load_escalations()

    escalation = {
        "id": str(uuid.uuid4()),
        "question": question,
        "reason": reason,
        "status": "pending",
        "expert_answer": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "resolved_at": None
    }

    records.append(escalation)
    save_escalations(records)

    return escalation


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Knowledge Brain API is running"
    }

# Check ingestion status
@app.get("/ingestion/status")
def get_ingestion_status():

    article_file = Path("articles.json")
    chunks_file = Path("chunks.json")

    articles = []
    chunks = []

    if article_file.exists():
        with open(article_file, "r", encoding="utf-8") as file:
            articles = json.load(file)

    if chunks_file.exists():
        with open(chunks_file, "r", encoding="utf-8") as file:
            chunks = json.load(file)

    return {
        "status": "sample_data_available",
        "articles_processed": len(articles),
        "chunks_created": len(chunks),
        "message": "Current extracted sample data is available."
    }

# Start article ingestion
@app.post("/ingestion/run")
def run_ingestion():

    project_folder = Path(__file__).parent

    scripts = [
        "multi_article_extractor.py",
        "chunker.py"
    ]

    outputs = []

    for script in scripts:

        result = subprocess.run(
            [sys.executable, script],
            cwd=project_folder,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise HTTPException(
                status_code=500,
                detail={
                    "failed_script": script,
                    "error": result.stderr
                }
            )

        outputs.append({
            "script": script,
            "output": result.stdout
        })

    return {
        "status": "success",
        "message": "Article ingestion and chunking completed.",
        "steps": outputs
    }


# Search knowledge
@app.post("/query")
def query_knowledge(request: QuestionRequest):

    results = search_knowledge(request.question)

    if not results or results[0]["score"] < 2:

        escalation = create_escalation(
            request.question,
            "Insufficient relevant information in the knowledge base"
        )

        return {
            "status": "escalation_required",
            "question": request.question,
            "answer": "Human support is required.",
            "escalation_id": escalation["id"]
        }

    best_result = results[0]

    return {
        "status": "success",
        "question": request.question,
        "answer": best_result["text"],
        "source_article": best_result["article_title"],
        "citation": best_result["source_url"],
        "relevance_score": best_result["score"]
    }


# Create escalation manually
@app.post("/escalations")
def create_escalation_endpoint(request: EscalationRequest):

    escalation = create_escalation(
        request.question,
        request.reason
    )

    return {
        "message": "Escalation created successfully",
        "escalation": escalation
    }


# View all escalations
@app.get("/escalations")
def get_escalations():
    return load_escalations()


# Resolve an escalation
@app.post("/escalations/{escalation_id}/resolve")
def resolve_escalation(
    escalation_id: str,
    request: ResolveRequest
):

    records = load_escalations()

    for escalation in records:

        if escalation["id"] == escalation_id:

            if escalation["status"] == "resolved":
                raise HTTPException(
                    status_code=400,
                    detail="This escalation is already resolved"
                )

            escalation["expert_answer"] = request.expert_answer
            escalation["status"] = "resolved"
            escalation["resolved_at"] = datetime.now(
                timezone.utc
            ).isoformat()

            save_escalations(records)

            return {
                "message": "Escalation resolved successfully",
                "escalation": escalation
            }

    raise HTTPException(
        status_code=404,
        detail="Escalation not found"
    )
