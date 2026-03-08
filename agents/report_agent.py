from crewai import Agent
from config.llm_config import llm
from mcp.mcp_server import mcp_server
from utils.logger import log
from typing import Dict, Any, List


def get_context(query: str, top_k: int = 10) -> str:
    """Retrieve comprehensive context from vector database"""
    return mcp_server.call_tool("retrieve_context", query=query, top_k=top_k)


class ReportAgent:
    """Agent responsible for generating research reports"""
    
    def __init__(self):
        self.agent = Agent(
            role="Research Report Writer",
            goal="Synthesize research findings into comprehensive, well-structured reports with proper citations",
            backstory="""You are an experienced research writer and technical communicator. 
            You excel at synthesizing complex information from multiple sources into clear, 
            coherent reports. Your writing is precise, well-organized, and properly cited.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
        log.info("Initialized Report Agent")
    
    def generate_report(
        self,
        topic: str,
        findings: Dict[str, Any],
        sources: List[Dict[str, Any]] = None
    ) -> str:
        """
        Generate comprehensive research report
        
        Args:
            topic: Research topic
            findings: Research findings and data
            sources: List of sources used
            
        Returns:
            Formatted research report
        """
        try:
            log.info(f"Generating report for: {topic}")
            
            # Retrieve additional context
            context = get_context(topic, top_k=10)
            
            # Build report structure
            report = self._build_report_structure(topic, findings, sources, context)
            
            log.info("Report generation completed")
            return report
            
        except Exception as e:
            log.error(f"Report generation error: {e}")
            return f"Error generating report: {str(e)}"
    
    def _build_report_structure(
        self,
        topic: str,
        findings: Dict[str, Any],
        sources: List[Dict[str, Any]],
        context: str
    ) -> str:
        """Build structured report"""
        
        report_sections = []
        
        # Title
        report_sections.append(f"# Research Report: {topic}\n")
        
        # Executive Summary
        report_sections.append("## Executive Summary\n")
        report_sections.append(f"This report presents comprehensive research findings on {topic}.\n")
        
        # Overview
        report_sections.append("## Overview\n")
        report_sections.append(f"{context[:500]}...\n")
        
        # Key Findings
        report_sections.append("## Key Findings\n")
        if findings:
            for key, value in findings.items():
                report_sections.append(f"- {key}: {value}\n")
        
        # Methodology
        report_sections.append("## Methodology\n")
        report_sections.append("Research conducted using multi-agent system with:\n")
        report_sections.append("- Web search and academic databases\n")
        report_sections.append("- Document analysis and extraction\n")
        report_sections.append("- Fact verification and cross-referencing\n")
        report_sections.append("- RAG-based information retrieval\n")
        
        # Sources
        if sources:
            report_sections.append("## References\n")
            for i, source in enumerate(sources, 1):
                title = source.get('title', 'Unknown')
                url = source.get('url', '')
                report_sections.append(f"{i}. {title}\n   {url}\n")
        
        # Conclusion
        report_sections.append("## Conclusion\n")
        report_sections.append(f"This research provides comprehensive insights into {topic}.\n")
        
        return "\n".join(report_sections)
    
    def generate_summary(self, topic: str, max_length: int = 500) -> str:
        """
        Generate brief summary using LLM
        
        Args:
            topic: Research topic
            max_length: Maximum summary length
            
        Returns:
            Summary text
        """
        try:
            log.info(f"Generating summary for: {topic}")
            
            # Retrieve context from vector database
            context = get_context(topic, top_k=5)
            
            # Use LLM to generate summary
            prompt = f"""Based on the following information, write a comprehensive research summary about "{topic}".

Context:
{context}

Please provide:
1. A brief overview of the topic
2. Key findings and important points
3. Main concepts and their significance
4. Any notable trends or patterns

Write a clear, informative summary in markdown format."""

            # Generate summary using LLM
            response = llm.invoke(prompt)
            
            # Extract text from response
            if hasattr(response, 'content'):
                summary = response.content
            else:
                summary = str(response)
            
            log.info("Summary generated successfully")
            return summary
            
        except Exception as e:
            log.error(f"Summary generation error: {e}")
            return f"# Research Summary: {topic}\n\nError generating summary: {str(e)}\n\nPlease try again or use comprehensive research mode."
    
    def get_agent(self) -> Agent:
        """Return the CrewAI agent"""
        return self.agent


# Global instance
report_agent = ReportAgent()
