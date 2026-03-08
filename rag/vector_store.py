from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from rag.embeddings import embedding_service
from config.settings import settings
from utils.logger import log
from typing import List, Optional
import os


class VectorStore:
    """Chroma vector database for document storage and retrieval"""
    
    def __init__(self, collection_name: str = "research_docs"):
        self.collection_name = collection_name
        self.persist_directory = str(settings.chroma_path)
        
        # Create directory if it doesn't exist
        os.makedirs(self.persist_directory, exist_ok=True)
        
        # Initialize Chroma
        self.vectorstore = Chroma(
            collection_name=collection_name,
            embedding_function=embedding_service.model,
            persist_directory=self.persist_directory
        )
        
        log.info(f"Initialized vector store: {collection_name}")
    
    def add_documents(self, documents: List[Document]) -> List[str]:
        """
        Add documents to vector store
        
        Args:
            documents: List of Document objects
            
        Returns:
            List of document IDs
        """
        try:
            log.info(f"Adding {len(documents)} documents to vector store")
            ids = self.vectorstore.add_documents(documents)
            log.info(f"Added documents with IDs: {len(ids)}")
            return ids
        except Exception as e:
            log.error(f"Error adding documents: {e}")
            return []
    
    def add_texts(self, texts: List[str], metadatas: List[dict] = None) -> List[str]:
        """
        Add texts directly to vector store
        
        Args:
            texts: List of text strings
            metadatas: Optional metadata for each text
            
        Returns:
            List of document IDs
        """
        try:
            log.info(f"Adding {len(texts)} texts to vector store")
            ids = self.vectorstore.add_texts(texts, metadatas=metadatas)
            return ids
        except Exception as e:
            log.error(f"Error adding texts: {e}")
            return []
    
    def similarity_search(self, query: str, k: int = None) -> List[Document]:
        """
        Search for similar documents
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of similar documents
        """
        try:
            k = k or settings.top_k_results
            log.info(f"Searching for: {query} (top {k})")
            
            results = self.vectorstore.similarity_search(query, k=k)
            log.info(f"Found {len(results)} results")
            return results
            
        except Exception as e:
            log.error(f"Similarity search error: {e}")
            return []
    
    def similarity_search_with_score(self, query: str, k: int = None) -> List[tuple]:
        """
        Search with relevance scores
        
        Args:
            query: Search query
            k: Number of results
            
        Returns:
            List of (Document, score) tuples
        """
        try:
            k = k or settings.top_k_results
            results = self.vectorstore.similarity_search_with_score(query, k=k)
            return results
        except Exception as e:
            log.error(f"Similarity search with score error: {e}")
            return []
    
    def delete_collection(self):
        """Delete the entire collection"""
        try:
            self.vectorstore.delete_collection()
            log.info(f"Deleted collection: {self.collection_name}")
        except Exception as e:
            log.error(f"Error deleting collection: {e}")
    
    def get_collection_count(self) -> int:
        """Get number of documents in collection"""
        try:
            return self.vectorstore._collection.count()
        except Exception as e:
            log.error(f"Error getting count: {e}")
            return 0


# Global instance
vector_store = VectorStore()
