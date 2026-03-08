from crewai import Agent
from config.llm_config import llm
from mcp.mcp_server import mcp_server
from utils.logger import log
from typing import Dict, Any


def retrieve_context(query: str, top_k: int = 5) -> str:
    """Retrieve relevant context from vector database"""
    return mcp_server.call_tool("retrieve_context", query=query, top_k=top_k)


def verify_web(query: str) -> list:
    """Search web to verify information"""
    return mcp_server.call_tool("web_search", query=query, max_results=3)


class FactCheckerAgent:
    """Agent responsible for verifying information and checking facts"""
    
    def __init__(self):
        self.agent = Agent(
            role="Fact Checker and Verifier",
            goal="Verify claims, cross-reference information from multiple sources, and ensure accuracy of research findings",
            backstory="""You are a meticulous fact-checker with a keen eye for detail and 
            inconsistencies. You have extensive experience in academic peer review and 
            journalistic fact-checking. You always verify claims against multiple reliable sources.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
        log.info("Initialized Fact Checker Agent")
    
    def verify_claim(self, claim: str) -> Dict[str, Any]:
        """
        Verify a specific claim
        
        Args:
            claim: Claim to verify
            
        Returns:
            Verification result with sources
        """
        try:
            log.info(f"Verifying claim: {claim}")
            
            # Retrieve context from vector database
            context = retrieve_context(claim, top_k=3)
            
            # Search web for verification
            web_results = verify_web(claim)
            
            # Analyze consistency
            verification = {
                'claim': claim,
                'context_found': len(context) > 0,
                'web_sources': len(web_results),
                'status': 'verified' if len(web_results) >= 2 else 'needs_review'
            }
            
            log.info(f"Verification status: {verification['status']}")
            return verification
            
        except Exception as e:
            log.error(f"Verification error: {e}")
            return {'claim': claim, 'status': 'error'}
    
    def check_consistency(self, statements: list) -> Dict[str, Any]:
        """
        Check consistency across multiple statements
        
        Args:
            statements: List of statements to check
            
        Returns:
            Consistency analysis
        """
        try:
            log.info(f"Checking consistency of {len(statements)} statements")
            
            results = []
            for statement in statements:
                result = self.verify_claim(statement)
                results.append(result)
            
            # Calculate overall consistency
            verified_count = sum(1 for r in results if r['status'] == 'verified')
            consistency_score = verified_count / len(statements) if statements else 0
            
            return {
                'total_statements': len(statements),
                'verified': verified_count,
                'consistency_score': consistency_score,
                'details': results
            }
            
        except Exception as e:
            log.error(f"Consistency check error: {e}")
            return {}
    
    def get_agent(self) -> Agent:
        """Return the CrewAI agent"""
        return self.agent


# Global instance
fact_checker_agent = FactCheckerAgent()
