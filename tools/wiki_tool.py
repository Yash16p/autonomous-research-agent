import wikipedia
from utils.logger import log
from typing import Optional, List


class WikipediaTool:
    """Search and retrieve Wikipedia content"""
    
    def search(self, query: str, results: int = 5) -> List[str]:
        """
        Search Wikipedia for topics
        
        Args:
            query: Search query
            results: Number of results
            
        Returns:
            List of page titles
        """
        try:
            log.info(f"Searching Wikipedia for: {query}")
            return wikipedia.search(query, results=results)
        except Exception as e:
            log.error(f"Wikipedia search error: {e}")
            return []
    
    def get_summary(self, title: str, sentences: int = 5) -> Optional[str]:
        """
        Get summary of Wikipedia page
        
        Args:
            title: Page title
            sentences: Number of sentences in summary
            
        Returns:
            Summary text or None
        """
        try:
            log.info(f"Getting Wikipedia summary for: {title}")
            return wikipedia.summary(title, sentences=sentences)
        except wikipedia.exceptions.DisambiguationError as e:
            log.warning(f"Disambiguation needed: {e.options[:3]}")
            return None
        except wikipedia.exceptions.PageError:
            log.error(f"Page not found: {title}")
            return None
        except Exception as e:
            log.error(f"Wikipedia summary error: {e}")
            return None
    
    def get_page_content(self, title: str) -> Optional[str]:
        """
        Get full content of Wikipedia page
        
        Args:
            title: Page title
            
        Returns:
            Full page content or None
        """
        try:
            log.info(f"Getting Wikipedia page: {title}")
            page = wikipedia.page(title)
            return page.content
        except Exception as e:
            log.error(f"Wikipedia page error: {e}")
            return None
    
    def get_page_url(self, title: str) -> Optional[str]:
        """
        Get URL of Wikipedia page
        
        Args:
            title: Page title
            
        Returns:
            Page URL or None
        """
        try:
            page = wikipedia.page(title)
            return page.url
        except Exception as e:
            log.error(f"Wikipedia URL error: {e}")
            return None


# Global instance
wiki_tool = WikipediaTool()
