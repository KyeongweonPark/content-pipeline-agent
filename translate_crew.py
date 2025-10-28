from crewai.project import CrewBase, agent, task, crew
from crewai import Agent, Task, Crew
from pydantic import BaseModel


class TranslatedResult(BaseModel):
    title: str
    reasult: str


@CrewBase
class TranslateCrew:

    @agent
    def trans_expert(self):
        return Agent(
            role="English to Korean translator",
            goal="Analyze the contents ",
            backstory="""You are an experienced translation specialist with expertise in content optimization. 
            You have an expert nuclear power plant background.
            """,
            verbose=True,
        )

    @task
    def translate(self):
        return Task(
            description="""Analyze the blog post for SEO effectiveness and provide:
            
            1. Do not forge or make up new contents.
               
            2. A clear translation considering techinical context.
            
            Contents to analyze: {content}
            
            """,
            expected_output="""Translated contents in Korean""",
            agent=self.trans_expert(),
            # output_pydantic=TranslatedResult,
            markdown= True,
            output_file= "output/final_report.md",
            create_directory= True,
        )

    @crew
    def crew(self):
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            verbose=True,
        )