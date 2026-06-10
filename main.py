from fastapi import FastAPI
from pydantic import BaseModel

from app.agents import ResearchWorkflow
from app.rag import RAGPipeline

app = FastAPI(title="Multi-Agent AI Research Assistant")
workflow = ResearchWorkflow()
rag = RAGPipeline()


class ResearchRequest(BaseModel):
    query: str


class ResearchResponse(BaseModel):
    plan: dict
    evidence: list[str]
    summary: str
    citations: list[str]


@app.get("/health")
def health():
    return {"status": "ok", "service": "multi-agent-research-assistant"}


@app.post("/research/analyze", response_model=ResearchResponse)
def analyze(request: ResearchRequest):
    plan = workflow.plan(request.query)
    evidence = workflow.retrieve(request.query)
    summary = workflow.summarize(request.query, evidence)
    citations = workflow.cite(request.query)

    return {
        "plan": plan,
        "evidence": evidence,
        "summary": summary,
        "citations": citations,
    }


@app.post("/research/rag")
def rag_search(request: ResearchRequest):
    embedding = rag.embed(request.query)
    documents = rag.retrieve(request.query)

    return {
        "query": request.query,
        "embedding_model": rag.embedding_model,
        "embedding_dimension": len(embedding),
        "documents": documents,
    }
