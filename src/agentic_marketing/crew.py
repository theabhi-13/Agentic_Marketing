from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from agentic_marketing.tools.llm import openrouter_llm
from agentic_marketing.tools.tavily_search_tool import tavily_search


@CrewBase
class agentic_marketing_crew:
    'Agentic Marketing Crew'

    agents: list[BaseAgent]
    tasks: list[Task]

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'    

    #=====agents=====

    # Agent 1
    @agent
    def market_intelligence_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config["market_intelligence_strategist"],
            llm=openrouter_llm,
            tools=[
                tavily_search
            ],
            verbose=True
        )


    #======tasks======

    @task
    def technographic_lead_discovery(self) -> Task:
        return Task(
            config=self.tasks_config['technographic_lead_discovery_and_opportunity_auditing'],
            agent=self.market_intelligence_strategist()
        )


        # ===== Crew =====

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            verbose=False
        )