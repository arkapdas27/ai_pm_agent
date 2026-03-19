import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import TavilySearchTool
from dotenv import load_dotenv

load_dotenv()

# 1. Setup the Tool
# Initialize the tool - it will automatically find your TAVILY_API_KEY from .env
search_tool = TavilySearchTool()

# 2. Setup the Brain (Gemini 2.5 Flash)
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# 3. Define the Agents
scout = Agent(
    role='Technical Scout',
    goal='Find the 3 most recent technical product updates for {competitor}',
    backstory='You are a high-speed research bot. You find facts, not opinions.',
    tools=[search_tool], # Use the new tool here
    llm=gemini_llm,
    verbose=True
)

analyst = Agent(
    role='Business Analyst',
    goal='Summarize the technical impact of {competitor}\'s moves',
    backstory='You are a strategic PM. You turn raw data into roadmap insights.',
    llm=gemini_llm,
    verbose=True
)

# 4. Define the Tasks
research_task = Task(
    description='Search for {competitor}\'s latest 2025/2026 feature releases via their changelog or blog.',
    expected_output='A raw list of 3 new features.',
    agent=scout
)

analysis_task = Task(
    description='Analyze the Scout\'s findings. What is the #1 threat to our product?',
    expected_output='A clear "threat assessment" paragraph with a recommendation.',
    agent=analyst,
    context=[research_task]
)

# 5. Run the Crew
my_crew = Crew(
    agents=[scout, analyst],
    tasks=[research_task, analysis_task],
    process=Process.sequential
)

result = my_crew.kickoff(inputs={'competitor': 'Cursor'})
print(result)