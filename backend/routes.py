from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from crew.research_crew import research_crew
from rag.retriever import retriever
from utils.logger import log
from typing import Optional, List, Dict, Any


router = APIRouter(prefix="/api", tags=["research"])


# Request/Response Models
class ResearchRequest(BaseModel):
    topic: str
    mode: str = "full"  # full or quick


class ResearchResponse(BaseModel):
    topic: str
    status: str
    report: Optional[str] = None
    error: Optional[str] = None


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5


class QueryResponse(BaseModel):
    query: str
    results: List[Dict[str, Any]]


class IndexRequest(BaseModel):
    texts: List[str]
    metadatas: Optional[List[dict]] = None


class IndexResponse(BaseModel):
    status: str
    indexed_count: int


# Research Endpoints
@router.post("/research", response_model=ResearchResponse)
async def conduct_research(request: ResearchRequest):
    """
    Conduct research on a topic
    
    Args:
        request: Research request with topic and mode
        
    Returns:
        Research results with report
    """
    try:
        log.info(f"Research request received: {request.topic} (mode: {request.mode})")
        
        if request.mode == "quick":
            report = research_crew.quick_research(request.topic)
            return ResearchResponse(
                topic=request.topic,
                status="completed",
                report=report
            )
        else:
            result = research_crew.conduct_research(request.topic)
            return ResearchResponse(
                topic=result['topic'],
                status=result['status'],
                report=result.get('report'),
                error=result.get('error')
            )
            
    except Exception as e:
        log.error(f"Research endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/research/async")
async def conduct_research_async(request: ResearchRequest, background_tasks: BackgroundTasks):
    """
    Start research in background
    
    Args:
        request: Research request
        background_tasks: FastAPI background tasks
        
    Returns:
        Task started confirmation
    """
    try:
        log.info(f"Async research request: {request.topic}")
        
        # Add research to background tasks
        background_tasks.add_task(research_crew.conduct_research, request.topic)
        
        return {
            "status": "started",
            "topic": request.topic,
            "message": "Research started in background"
        }
        
    except Exception as e:
        log.error(f"Async research error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# RAG Endpoints
@router.post("/query", response_model=QueryResponse)
async def query_knowledge_base(request: QueryRequest):
    """
    Query the vector database
    
    Args:
        request: Query request
        
    Returns:
        Retrieved documents
    """
    try:
        log.info(f"Query request: {request.query}")
        
        results = retriever.retrieve(request.query, top_k=request.top_k)
        
        return QueryResponse(
            query=request.query,
            results=results
        )
        
    except Exception as e:
        log.error(f"Query endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/index", response_model=IndexResponse)
async def index_documents(request: IndexRequest):
    """
    Index documents into vector database
    
    Args:
        request: Index request with texts and metadata
        
    Returns:
        Indexing status
    """
    try:
        log.info(f"Index request: {len(request.texts)} documents")
        
        success = retriever.index_documents(request.texts, request.metadatas)
        
        return IndexResponse(
            status="success" if success else "failed",
            indexed_count=len(request.texts) if success else 0
        )
        
    except Exception as e:
        log.error(f"Index endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/index")
async def clear_index():
    """Clear all documents from vector database"""
    try:
        log.info("Clear index request")
        retriever.clear_index()
        return {"status": "success", "message": "Index cleared"}
    except Exception as e:
        log.error(f"Clear index error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Status Endpoints
@router.get("/status")
async def get_status():
    """Get system status"""
    try:
        from rag.vector_store import vector_store
        
        doc_count = vector_store.get_collection_count()
        
        return {
            "status": "operational",
            "documents_indexed": doc_count,
            "agents": ["planner", "searcher", "reader", "fact_checker", "reporter"]
        }
    except Exception as e:
        log.error(f"Status endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
