from mcp.tool_registry import tool_registry
from tools.web_search import web_search_tool
from tools.arxiv_search import arxiv_search_tool
from tools.pdf_reader import pdf_reader_tool
from tools.wiki_tool import wiki_tool
from rag.retriever import retriever
from utils.logger import log
from typing import Dict, Any


class MCPServer:
    """Model Context Protocol server for tool management"""
    
    def __init__(self):
        self.registry = tool_registry
        self._register_all_tools()
    
    def _register_all_tools(self):
        """Register all available tools"""
        
        # Web Search Tool
        self.registry.register_tool(
            name="web_search",
            description="Search the web for information using Tavily",
            function=web_search_tool.search,
            parameters={
                "query": {"type": "string", "description": "Search query"},
                "max_results": {"type": "integer", "description": "Maximum results", "default": 5}
            }
        )
        
        # Arxiv Search Tool
        self.registry.register_tool(
            name="arxiv_search",
            description="Search academic papers on Arxiv",
            function=arxiv_search_tool.search,
            parameters={
                "query": {"type": "string", "description": "Search query"},
                "max_results": {"type": "integer", "description": "Maximum results", "default": 10}
            }
        )
        
        # PDF Reader Tool
        self.registry.register_tool(
            name="pdf_extract",
            description="Extract text from PDF documents",
            function=pdf_reader_tool.extract_text,
            parameters={
                "pdf_path": {"type": "string", "description": "Path to PDF file"}
            }
        )
        
        # Wikipedia Tool
        self.registry.register_tool(
            name="wiki_search",
            description="Search Wikipedia for information",
            function=wiki_tool.search,
            parameters={
                "query": {"type": "string", "description": "Search query"},
                "results": {"type": "integer", "description": "Number of results", "default": 5}
            }
        )
        
        self.registry.register_tool(
            name="wiki_summary",
            description="Get Wikipedia page summary",
            function=wiki_tool.get_summary,
            parameters={
                "title": {"type": "string", "description": "Page title"},
                "sentences": {"type": "integer", "description": "Number of sentences", "default": 5}
            }
        )
        
        # RAG Retrieval Tool
        self.registry.register_tool(
            name="retrieve_context",
            description="Retrieve relevant context from vector database",
            function=retriever.retrieve_context,
            parameters={
                "query": {"type": "string", "description": "Search query"},
                "top_k": {"type": "integer", "description": "Number of results", "default": 5}
            }
        )
        
        self.registry.register_tool(
            name="index_documents",
            description="Index documents into vector database",
            function=retriever.index_documents,
            parameters={
                "texts": {"type": "array", "description": "List of text documents"},
                "metadatas": {"type": "array", "description": "Optional metadata", "default": None}
            }
        )
        
        log.info(f"Registered {len(self.registry.list_tools())} tools")
    
    def call_tool(self, tool_name: str, **kwargs) -> Any:
        """
        Call a tool through MCP
        
        Args:
            tool_name: Name of tool to call
            **kwargs: Tool parameters
            
        Returns:
            Tool result
        """
        try:
            log.info(f"MCP calling tool: {tool_name}")
            result = self.registry.execute_tool(tool_name, **kwargs)
            return result
        except Exception as e:
            log.error(f"MCP tool call error: {e}")
            raise
    
    def get_tool_schema(self, tool_name: str) -> Dict[str, Any]:
        """Get tool schema for agent"""
        tool = self.registry.get_tool(tool_name)
        if not tool:
            return {}
        
        return {
            'name': tool['name'],
            'description': tool['description'],
            'parameters': tool['parameters']
        }
    
    def list_available_tools(self) -> list:
        """List all available tools"""
        return self.registry.list_tools()


# Global MCP server instance
mcp_server = MCPServer()
