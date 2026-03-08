from pydantic_settings import BaseSettings
from typing import Optional
import os
from pathlib import Path


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # API Key
    google_api_key: Optional[str] = None
    tavily_api_key: Optional[str] = None
    
    # Application
    app_name: str = "Autonomous Research Assistant"
    app_version: str = "1.0.0"
    debug: bool = True
    log_level: str = "INFO"
    
    # Server Configuration
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    frontend_port: int = 8501
    
    # LLM Configuration
    default_llm_provider: str = "google"
    default_model: str = "gemini-pro"
    temperature: float = 0.7
    max_tokens: int = 4000
    
    # RAG Configuration
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k_results: int = 5
    chroma_persist_directory: str = "./chroma_db"
    
    # Agent Configuration
    max_iterations: int = 10
    agent_timeout: int = 300
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        
    @property
    def chroma_path(self) -> Path:
        """Get absolute path for Chroma database"""
        return Path(self.chroma_persist_directory).resolve()


# Global settings instance
settings = Settings()
