from crewai import Crew, Task, Process
from agents.planner_agent import planner_agent
from agents.search_agent import search_agent
from agents.reader_agent import reader_agent
from agents.fact_checker_agent import fact_checker_agent
from agents.report_agent import report_agent
from config.llm_config import llm
from utils.logger import log
from typing import Dict, Any


class ResearchCrew:
    """CrewAI orchestration for research workflow"""
    
    def __init__(self):
        self.planner = planner_agent.get_agent()
        self.searcher = search_agent.get_agent()
        self.reader = reader_agent.get_agent()
        self.fact_checker = fact_checker_agent.get_agent()
        self.reporter = report_agent.get_agent()
        
        log.info("Initialized Research Crew")
    
    def create_research_tasks(self, topic: str) -> list:
        """
        Create tasks for research workflow
        
        Args:
            topic: Research topic
            
        Returns:
            List of CrewAI tasks
        """
        
        # Task 1: Planning
        planning_task = Task(
            description=f"""Create a comprehensive research plan for: {topic}
            
            Break down the topic into:
            1. Key research questions
            2. Subtopics to investigate
            3. Types of sources needed
            4. Information to extract
            
            Provide a structured plan with clear steps.""",
            agent=self.planner,
            expected_output="Detailed research plan with tasks and subtopics"
        )
        
        # Task 2: Search
        search_task = Task(
            description=f"""Search for information on: {topic}
            
            Use multiple sources:
            - Academic papers (Arxiv)
            - Web articles and blogs
            - Wikipedia for background
            
            Find at least 10 relevant sources.
            Focus on recent and authoritative sources.""",
            agent=self.searcher,
            expected_output="List of relevant sources with titles, URLs, and summaries"
        )
        
        # Task 3: Reading and Indexing
        reading_task = Task(
            description=f"""Process and index the found sources about: {topic}
            
            For each source:
            1. Extract key information
            2. Identify main concepts and findings
            3. Index content into vector database
            
            Ensure all relevant information is captured.""",
            agent=self.reader,
            expected_output="Processed and indexed documents with key information extracted"
        )
        
        # Task 4: Fact Checking
        verification_task = Task(
            description=f"""Verify the information gathered about: {topic}
            
            Check:
            1. Consistency across sources
            2. Accuracy of key claims
            3. Reliability of sources
            
            Flag any inconsistencies or unverified claims.""",
            agent=self.fact_checker,
            expected_output="Verification report with consistency analysis"
        )
        
        # Task 5: Report Generation
        report_task = Task(
            description=f"""Generate comprehensive research report on: {topic}
            
            Include:
            1. Executive summary
            2. Overview of the topic
            3. Key findings and insights
            4. Methodology
            5. Detailed analysis
            6. References
            7. Conclusion
            
            Use retrieved context and verified information.
            Ensure proper citations.""",
            agent=self.reporter,
            expected_output="Complete research report in markdown format"
        )
        
        return [
            planning_task,
            search_task,
            reading_task,
            verification_task,
            report_task
        ]
    
    def conduct_research(self, topic: str) -> Dict[str, Any]:
        """
        Execute full research workflow
        
        Args:
            topic: Research topic
            
        Returns:
            Research results including report
        """
        try:
            log.info(f"Starting research on: {topic}")
            
            # Create tasks
            tasks = self.create_research_tasks(topic)
            
            # Create crew
            crew = Crew(
                agents=[
                    self.planner,
                    self.searcher,
                    self.reader,
                    self.fact_checker,
                    self.reporter
                ],
                tasks=tasks,
                process=Process.sequential,
                verbose=True,
                manager_llm=llm  # Explicitly set the LLM for the crew
            )
            
            # Execute research
            log.info("Executing research crew...")
            result = crew.kickoff()
            
            log.info("Research completed successfully")
            
            return {
                'topic': topic,
                'status': 'completed',
                'report': str(result),
                'tasks_completed': len(tasks)
            }
            
        except Exception as e:
            log.error(f"Research execution error: {e}")
            return {
                'topic': topic,
                'status': 'error',
                'error': str(e)
            }
    
    def quick_research(self, topic: str) -> str:
        """
        Quick research with simplified workflow
        
        Args:
            topic: Research topic
            
        Returns:
            Brief research summary
        """
        try:
            log.info(f"Quick research on: {topic}")
            
            # Search for information
            log.info("Searching for sources...")
            search_results = search_agent.search_topic(topic)
            
            # Extract texts for indexing
            texts = []
            sources = []
            
            for source_type, results in search_results.items():
                if isinstance(results, list):
                    for item in results:
                        if isinstance(item, dict):
                            content = item.get('content') or item.get('summary', '')
                            if content:
                                texts.append(content)
                                sources.append(item)
            
            log.info(f"Found {len(texts)} documents to process")
            
            # Index documents if found
            if texts:
                log.info("Indexing documents...")
                reader_agent.index_content(texts)
            else:
                log.warning("No documents found to index")
                return f"# Research Summary: {topic}\n\nNo relevant information found. Please try:\n- Checking your internet connection\n- Verifying API keys are valid\n- Using a different search term\n- Trying comprehensive research mode"
            
            # Generate report using LLM
            log.info("Generating summary report...")
            report = report_agent.generate_summary(topic)
            
            # Add sources section
            if sources:
                report += "\n\n## Sources\n\n"
                for i, source in enumerate(sources[:5], 1):
                    title = source.get('title', 'Unknown')
                    url = source.get('url', '')
                    if url:
                        report += f"{i}. [{title}]({url})\n"
                    else:
                        report += f"{i}. {title}\n"
            
            log.info("Quick research completed successfully")
            return report
            
        except Exception as e:
            log.error(f"Quick research error: {e}")
            return f"# Research Error\n\nAn error occurred during research: {str(e)}\n\nPlease check:\n- API keys are configured correctly\n- Internet connection is active\n- Backend logs for more details"


# Global instance
research_crew = ResearchCrew()
