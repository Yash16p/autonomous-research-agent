from crewai import Agent
from config.llm_config import llm
from mcp.mcp_server import mcp_server
from utils.logger import log
from typing import Optional


def read_pdf(pdf_path: str) -> Optional[str]:
    """Extract text from PDF document"""
    return mcp_server.call_tool("pdf_extract", pdf_path=pdf_path)


def get_wiki_content(title: str) -> Optional[str]:
    """Get full Wikipedia page content"""
    return mcp_server.call_tool("wiki_summary", title=title, sentences=10)


def index_documents(texts: list, metadatas: list = None) -> bool:
    """Index documents into vector database"""
    return mcp_server.call_tool("index_documents", texts=texts, metadatas=metadatas)


class ReaderAgent:
    """Agent responsible for reading and processing documents"""
    
    def __init__(self):
        self.agent = Agent(
            role="Document Reader and Processor",
            goal="Read, extract, and process information from various document sources and index them for retrieval",
            backstory="""You are an expert document analyst with exceptional reading comprehension 
            and information extraction skills. You can quickly process large volumes of text, 
            identify key information, and organize it effectively.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
        log.info("Initialized Reader Agent")
    
    def process_document(self, doc_path: str, doc_type: str = "pdf") -> Optional[str]:
        """
        Process a document and extract text
        
        Args:
            doc_path: Path to document
            doc_type: Type of document (pdf, wiki)
            
        Returns:
            Extracted text
        """
        try:
            log.info(f"Processing {doc_type} document: {doc_path}")
            
            if doc_type == "pdf":
                text = read_pdf(doc_path)
            elif doc_type == "wiki":
                text = get_wiki_content(doc_path)
            else:
                log.warning(f"Unsupported document type: {doc_type}")
                return None
            
            return text
            
        except Exception as e:
            log.error(f"Document processing error: {e}")
            return None
    
    def index_content(self, texts: list, metadatas: list = None) -> bool:
        """
        Index processed content into vector database
        
        Args:
            texts: List of text documents
            metadatas: Optional metadata for each document
            
        Returns:
            Success status
        """
        try:
            log.info(f"Indexing {len(texts)} documents")
            success = index_documents(texts, metadatas)
            return success
        except Exception as e:
            log.error(f"Indexing error: {e}")
            return False
    
    def get_agent(self) -> Agent:
        """Return the CrewAI agent"""
        return self.agent


# Global instance
reader_agent = ReaderAgent()
