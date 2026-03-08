from tavily import TavilyClient
from config.settings import settings
from utils.logger import log
from typing import List, Dict, Any


class WebSearchTool:
    """Web search tool using Tavily API"""
    
    def __init__(self):
        self.client = TavilyClient(api_key=settings.tavily_api_key)
        
    def search(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Search the web for information
        
        Args:
            query: Search query
            max_results: Maximum number of results
            
        Returns:
            List of search results with title, url, content
        """
        try:
            log.info(f"Searching web for: {query}")
            
            response = self.client.search(
                query=query,
                max_results=max_results,
                search_depth="advanced"
            )
            
            results = []
            for item in response.get('results', []):
                results.append({
                    'title': item.get('title', ''),
                    'url': item.get('url', ''),
                    'content': item.get('content', ''),
                    'score': item.get('score', 0)
                })
            
            log.info(f"Found {len(results)} results")
            return results
            
        except Exception as e:
            log.error(f"Web search error: {e}")
            return []
    
    def get_answer(self, query: str) -> str:
        """
        Get direct answer to query
        
        Args:
            query: Question to answer
            
        Returns:
            Answer string
        """
        try:
            response = self.client.qna_search(query=query)
            return response.get('answer', '')
        except Exception as e:
            log.error(f"QnA search error: {e}")
            return ""


# Global instance
web_search_tool = WebSearchTool()
