from langchain_google_genai import ChatGoogleGenerativeAI
from config.settings import settings
from typing import Optional


class LLMConfig:
    """LLM configuration and initialization"""
    
    @staticmethod
    def get_llm(
        provider: Optional[str] = None,
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ):
        """
        Get configured LLM instance
        
        Args:
            provider: LLM provider (google, openai, anthropic)
            model: Model name
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            
        Returns:
            Configured LLM instance
        """
        provider = provider or settings.default_llm_provider
        model = model or settings.default_model
        temperature = temperature or settings.temperature
        max_tokens = max_tokens or settings.max_tokens
        
        if provider == "google":
            return ChatGoogleGenerativeAI(
                model=model,
                temperature=temperature,
                max_output_tokens=max_tokens,
                google_api_key=settings.google_api_key
            )
        
        elif provider == "openai":
            try:
                from langchain_openai import ChatOpenAI
                return ChatOpenAI(
                    model=model,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    openai_api_key=settings.openai_api_key
                )
            except ImportError:
                raise ValueError("OpenAI provider requires langchain-openai package. Install with: pip install langchain-openai")
        
        elif provider == "anthropic":
            try:
                from langchain_community.chat_models import ChatAnthropic
                return ChatAnthropic(
                    model=model,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    anthropic_api_key=settings.anthropic_api_key
                )
            except ImportError:
                raise ValueError("Anthropic provider requires langchain-anthropic package. Install with: pip install langchain-anthropic")
        
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")
    
    @staticmethod
    def get_embedding_model():
        """Get embedding model for RAG"""
        from langchain_community.embeddings import HuggingFaceEmbeddings
        
        return HuggingFaceEmbeddings(
            model_name=settings.embedding_model,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )


# Global LLM instance
llm = LLMConfig.get_llm()
embedding_model = LLMConfig.get_embedding_model()
