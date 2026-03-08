from langchain_community.embeddings import HuggingFaceEmbeddings
from config.settings import settings
from utils.logger import log
from typing import List


class EmbeddingService:
    """Service for generating text embeddings"""
    
    def __init__(self):
        log.info(f"Loading embedding model: {settings.embedding_model}")
        self.model = HuggingFaceEmbeddings(
            model_name=settings.embedding_model,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
    
    def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for single text
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector
        """
        try:
            return self.model.embed_query(text)
        except Exception as e:
            log.error(f"Embedding error: {e}")
            return []
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts
        
        Args:
            texts: List of input texts
            
        Returns:
            List of embedding vectors
        """
        try:
            log.info(f"Embedding {len(texts)} documents")
            return self.model.embed_documents(texts)
        except Exception as e:
            log.error(f"Batch embedding error: {e}")
            return []


# Global instance
embedding_service = EmbeddingService()
