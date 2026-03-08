import fitz  # PyMuPDF
from pathlib import Path
from utils.logger import log
from typing import Optional


class PDFReaderTool:
    """Extract text from PDF documents"""
    
    def extract_text(self, pdf_path: str) -> Optional[str]:
        """
        Extract all text from PDF
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            Extracted text or None if error
        """
        try:
            log.info(f"Extracting text from: {pdf_path}")
            
            doc = fitz.open(pdf_path)
            text = ""
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text += page.get_text()
            
            doc.close()
            
            log.info(f"Extracted {len(text)} characters from {len(doc)} pages")
            return text
            
        except Exception as e:
            log.error(f"PDF extraction error: {e}")
            return None
    
    def extract_metadata(self, pdf_path: str) -> dict:
        """
        Extract PDF metadata
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            Dictionary of metadata
        """
        try:
            doc = fitz.open(pdf_path)
            metadata = doc.metadata
            doc.close()
            return metadata
        except Exception as e:
            log.error(f"Metadata extraction error: {e}")
            return {}
    
    def extract_page(self, pdf_path: str, page_num: int) -> Optional[str]:
        """
        Extract text from specific page
        
        Args:
            pdf_path: Path to PDF file
            page_num: Page number (0-indexed)
            
        Returns:
            Page text or None
        """
        try:
            doc = fitz.open(pdf_path)
            if page_num >= len(doc):
                return None
            
            page = doc[page_num]
            text = page.get_text()
            doc.close()
            
            return text
        except Exception as e:
            log.error(f"Page extraction error: {e}")
            return None


# Global instance
pdf_reader_tool = PDFReaderTool()
