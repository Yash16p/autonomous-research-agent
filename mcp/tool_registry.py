from typing import Dict, Any, Callable, List
from utils.logger import log


class ToolRegistry:
    """Registry for MCP tools"""
    
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}
    
    def register_tool(
        self,
        name: str,
        description: str,
        function: Callable,
        parameters: Dict[str, Any]
    ):
        """
        Register a tool in the registry
        
        Args:
            name: Tool name
            description: Tool description
            function: Callable function
            parameters: Parameter schema
        """
        self.tools[name] = {
            'name': name,
            'description': description,
            'function': function,
            'parameters': parameters
        }
        log.info(f"Registered tool: {name}")
    
    def get_tool(self, name: str) -> Dict[str, Any]:
        """Get tool by name"""
        return self.tools.get(name)
    
    def list_tools(self) -> List[str]:
        """List all registered tool names"""
        return list(self.tools.keys())
    
    def execute_tool(self, name: str, **kwargs) -> Any:
        """
        Execute a tool by name
        
        Args:
            name: Tool name
            **kwargs: Tool parameters
            
        Returns:
            Tool execution result
        """
        tool = self.get_tool(name)
        if not tool:
            raise ValueError(f"Tool not found: {name}")
        
        try:
            log.info(f"Executing tool: {name}")
            result = tool['function'](**kwargs)
            return result
        except Exception as e:
            log.error(f"Tool execution error: {e}")
            raise


# Global registry instance
tool_registry = ToolRegistry()
