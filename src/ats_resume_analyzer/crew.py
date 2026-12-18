import os


from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool
)






@CrewBase
class AtsResumeAnalyzerCrew:
    """AtsResumeAnalyzer crew"""

    
    @agent
    def resume_content_extractor(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["resume_content_extractor"],
            
            
            tools=[				FileReadTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-3.5-flash-lite",
                
                
            ),
            
        )
        
    
    @agent
    def ats_resume_analysis_expert(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["ats_resume_analysis_expert"],
            
            
            tools=[],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-3.5-flash-lite",
                
                
            ),
            
        )
        
    

    
    @task
    def extract_resume_content(self) -> Task:
        return Task(
            config=self.tasks_config["extract_resume_content"],
            markdown=False,
            
            
        )
    
    @task
    def ats_resume_analysis(self) -> Task:
        return Task(
            config=self.tasks_config["ats_resume_analysis"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the AtsResumeAnalyzer crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="gemini/gemini-3.5-flash-lite"),
        )



