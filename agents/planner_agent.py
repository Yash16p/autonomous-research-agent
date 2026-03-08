from crewai import Agent
from config.llm_config import llm
from utils.logger import log


class PlannerAgent:
    """Agent responsible for planning research tasks"""
    
    def __init__(self):
        self.agent = Agent(
            role="Research Planner",
            goal="Break down research topics into actionable tasks and create comprehensive research plans",
            backstory="""You are an expert research planner with years of experience in academic 
            and industry research. You excel at decomposing complex topics into manageable subtasks, 
            identifying key areas to investigate, and creating structured research plans.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
        log.info("Initialized Planner Agent")
    
    def create_plan(self, topic: str) -> dict:
        """
        Create a research plan for given topic
        
        Args:
            topic: Research topic
            
        Returns:
            Research plan with tasks
        """
        prompt = f"""
        Create a detailed research plan for the topic: "{topic}"
        
        Your plan should include:
        1. Key research questions to answer
        2. Specific subtopics to investigate
        3. Types of sources to search (papers, articles, documentation)
        4. Information to gather from each source
        5. Order of execution
        
        Format your response as a structured plan with clear steps.
        """
        
        try:
            log.info(f"Creating research plan for: {topic}")
            # In actual implementation, this would use CrewAI's task execution
            # For now, returning a structured plan
            return {
                'topic': topic,
                'tasks': [
                    'Search for recent papers and articles',
                    'Identify key techniques and methodologies',
                    'Analyze current state of the art',
                    'Compare different approaches',
                    'Identify limitations and future directions'
                ]
            }
        except Exception as e:
            log.error(f"Planning error: {e}")
            return {'topic': topic, 'tasks': []}
    
    def get_agent(self) -> Agent:
        """Return the CrewAI agent"""
        return self.agent


# Global instance
planner_agent = PlannerAgent()
