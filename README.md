# 🤖 AI-Powered Competitive Intelligence Crew

## 🎯 Overview
As a Product Manager, keeping track of competitor moves is a manual, high-friction task. This project automates high-fidelity competitive research using a **multi-agent orchestration** framework. Instead of a single chatbot, this system uses a specialized "Scout" and "Strategist" to find and analyze technical updates.

## 🛠️ The Tech Stack
* **Orchestration:** [CrewAI](https://www.crewai.com/) (Sequential Process)
* **LLM "Brain":** Google Gemini 2.5 Flash (via Google AI Studio)
* **Search Engine:** Tavily AI (Optimized for LLM retrieval)
* **Environment:** Python 3.13 (macOS)

## 🏗️ Architecture & Roles
This system utilizes two distinct agents to ensure high-quality output:
1.  **The Technical Scout:** Focused on "Grounding." Uses the Tavily Search Tool to find verified technical changelogs and API documentation.
2.  **The Business Analyst:** Focused on "Strategy." Takes the Scout's raw data and maps it against internal product goals to identify market threats.

## 🚀 Getting Started
1. Clone the repo.
2. Create a virtual environment: `python3 -m venv venv && source venv/bin/activate`.
3. Install dependencies: `pip install crewai crewai_tools google-genai python-dotenv`.
4. Add your `GOOGLE_API_KEY` and `TAVILY_API_KEY` to a `.env` file.
5. Run the script: `python research_agent.py`.

## 📈 Roadmap & Future Iterations
- [ ] **Phase 2 (RAG):** Integrate a Vector Database (ChromaDB) to allow agents to compare web data against internal PRDs (Private Documents).
- [ ] **Phase 3 (Evaluation):** Implement "LLM-as-a-Judge" to score the accuracy of the Strategist's insights.