from crewai import Agent, Task
from config.llm_config import llm
from mcp.mcp_server import mcp_server
from utils.logger import log
from typing import List, Dict, Any


def web_search(query: str, max_results: int = 5) -> List[Dict[str, Any]]:
    """Search the web for information"""
    return mcp_server.call_tool("web_search", query=query, max_results=max_results)


def arxiv_search(query: str, max_results: int = 10) -> List[Dict[str, Any]]:
    """Search academic papers on Arxiv"""
    return mcp_server.call_tool("arxiv_search", query=query, max_results=max_results)


def wiki_search(query: str, results: int = 5) -> List[str]:
    """Search Wikipedia"""
    return mcp_server.call_tool("wiki_search", query=query, results=results)


class SearchAgent:
    """Agent responsible for searching and finding information"""
    
    def __init__(self):
        self.agent = Agent(
            role="Research Search Specialist",
            goal="Find relevant and high-quality sources of information including papers, articles, and documentation",
            backstory="""You are an expert information retrieval specialist with deep knowledge 
            of academic databases, search engines, and research repositories. You know how to craft 
            effective search queries and identify the most relevant sources.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
        log.info("Initialized Search Agent")
    
    def search_topic(self, topic: str, search_types: List[str] = None) -> Dict[str, Any]:
        """
        Search for information on topic
        
        Args:
            topic: Research topic
            search_types: Types of searches to perform (web, arxiv, wiki)
            
        Returns:
            Aggregated search results
        """
        if search_types is None:
            search_types = ['web', 'arxiv', 'wiki']
        
        results = {}
        
        try:
            log.info(f"Searching for: {topic}")
            
            if 'web' in search_types:
                results['web'] = web_search(topic)
            
            if 'arxiv' in search_types:
                results['arxiv'] = arxiv_search(topic)
            
            if 'wiki' in search_types:
                results['wiki'] = wiki_search(topic)
            
            log.info(f"Search completed with {len(results)} source types")
            return results
            
        except Exception as e:
            log.error(f"Search error: {e}")
            return {}
    
    def get_agent(self) -> Agent:
        """Return the CrewAI agent"""
        return self.agent


# Global instance
search_agent = SearchAgent()
