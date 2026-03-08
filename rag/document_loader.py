from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from config.settings import settings
from utils.logger import log
from typing import List


class DocumentLoader:
    """Load and process documents for RAG"""
    
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
    
    def load_text(self, text: str, metadata: dict = None) -> List[Document]:
        """
        Load and chunk text into documents
        
        Args:
            text: Input text
            metadata: Optional metadata for documents
            
        Returns:
            List of Document objects
        """
        try:
            log.info(f"Loading text of length {len(text)}")
            
            # Create document
            doc = Document(
                page_content=text,
                metadata=metadata or {}
            )
            
            # Split into chunks
            chunks = self.text_splitter.split_documents([doc])
            log.info(f"Split into {len(chunks)} chunks")
            
            return chunks
            
        except Exception as e:
            log.error(f"Document loading error: {e}")
            return []
    
    def load_multiple_texts(self, texts: List[str], metadatas: List[dict] = None) -> List[Document]:
        """
        Load multiple texts into documents
        
        Args:
            texts: List of input texts
            metadatas: Optional list of metadata dicts
            
        Returns:
            List of Document objects
        """
        try:
            log.info(f"Loading {len(texts)} texts")
            
            if metadatas is None:
                metadatas = [{}] * len(texts)
            
            all_chunks = []
            for text, metadata in zip(texts, metadatas):
                chunks = self.load_text(text, metadata)
                all_chunks.extend(chunks)
            
            log.info(f"Total chunks: {len(all_chunks)}")
            return all_chunks
            
        except Exception as e:
            log.error(f"Multiple document loading error: {e}")
            return []
    
    def chunk_text(self, text: str) -> List[str]:
        """
        Split text into chunks without creating Documents
        
        Args:
            text: Input text
            
        Returns:
            List of text chunks
        """
        try:
            chunks = self.text_splitter.split_text(text)
            return chunks
        except Exception as e:
            log.error(f"Text chunking error: {e}")
            return []


# Global instance
document_loader = DocumentLoader()
