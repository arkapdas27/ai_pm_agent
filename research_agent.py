import os
from google import genai # Note the new import path
from dotenv import load_dotenv
from tavily import TavilyClient

# 1. Setup
load_dotenv()
# The new Client automatically handles API versions for you
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def ai_research_agent(competitor_name):
    print(f"📡 Gemini 2.5 Pro is scanning for {competitor_name}...")

    # ACT: Get the data
    search_query = f"Latest product features and strategic shifts for {competitor_name} 2025-2026"
    search_result = tavily.search(query=search_query, search_depth="advanced")
    
    context = "\n".join([f"Source: {r['url']}\nContent: {r['content']}" for r in search_result['results']])

    # SYSTEM PROMPT
    prompt = f"""
    You are a Senior AI Product Manager. Conduct a competitive teardown of {competitor_name}.
    
    Using the data below:
    1. Identify 3 specific technical or product changes.
    2. For each change, write a 'PM Insight'—how does this threaten our market share?
    3. CITE YOUR SOURCES. Every claim must have a URL next to it.
    
    SEARCH DATA:
    {context}
    """

    # NEW SYNTAX: models.generate_content
    response = client.models.generate_content(
        model='gemini-2.5-flash', # The 2026 workhorse
        contents=prompt
    )
    
    return response.text

if __name__ == "__main__":
    result = ai_research_agent("Deel")
    print("\n--- GOOGLE GEN AI SDK: COMPETITIVE TEARDOWN ---\n")
    print(result)