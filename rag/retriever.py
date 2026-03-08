from rag.vector_store import vector_store
from rag.document_loader import document_loader
from utils.logger import log
from typing import List, Dict, Any


class Retriever:
    """RAG retrieval system"""
    
    def __init__(self):
        self.vector_store = vector_store
        self.document_loader = document_loader
    
    def index_documents(self, texts: List[str], metadatas: List[dict] = None) -> bool:
        """
        Index documents into vector store
        
        Args:
            texts: List of text documents
            metadatas: Optional metadata for each document
            
        Returns:
            Success status
        """
        try:
            log.info(f"Indexing {len(texts)} documents")
            
            # Load and chunk documents
            documents = self.document_loader.load_multiple_texts(texts, metadatas)
            
            # Add to vector store
            ids = self.vector_store.add_documents(documents)
            
            log.info(f"Successfully indexed {len(ids)} chunks")
            return len(ids) > 0
            
        except Exception as e:
            log.error(f"Indexing error: {e}")
            return False
    
    def retrieve(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents for query
        
        Args:
            query: Search query
            top_k: Number of results
            
        Returns:
            List of retrieved documents with metadata
        """
        try:
            log.info(f"Retrieving documents for: {query}")
            
            # Search vector store
            results = self.vector_store.similarity_search_with_score(query, k=top_k)
            
            # Format results
            retrieved_docs = []
            for doc, score in results:
                retrieved_docs.append({
                    'content': doc.page_content,
                    'metadata': doc.metadata,
                    'score': score
                })
            
            log.info(f"Retrieved {len(retrieved_docs)} documents")
            return retrieved_docs
            
        except Exception as e:
            log.error(f"Retrieval error: {e}")
            return []
    
    def retrieve_context(self, query: str, top_k: int = 5) -> str:
        """
        Retrieve and format context for LLM
        
        Args:
            query: Search query
            top_k: Number of results
            
        Returns:
            Formatted context string
        """
        try:
            docs = self.retrieve(query, top_k)
            
            if not docs:
                return "No relevant context found."
            
            # Format context
            context_parts = []
            for i, doc in enumerate(docs, 1):
                context_parts.append(f"[Source {i}]\n{doc['content']}\n")
            
            return "\n".join(context_parts)
            
        except Exception as e:
            log.error(f"Context retrieval error: {e}")
            return ""
    
    def clear_index(self):
        """Clear all documents from vector store"""
        try:
            self.vector_store.delete_collection()
            log.info("Cleared vector store")
        except Exception as e:
            log.error(f"Clear index error: {e}")


# Global instance
retriever = Retriever()
