from agents import PlannerAgent, GapAgent
from scraper import scrape
from evaluator import score_source
from rag_store import RAGStore
from llm import call_gemini

rag = RAGStore()

def run_research(query: str):
    planner = PlannerAgent()
    gap_agent = GapAgent()

    for plan in planner.plan(query):
        for doc in scrape(plan):
            doc["credibility"] = score_source(doc)
            rag.add(doc["content"], doc)

    retrieved = rag.retrieve(query)

    prompt = f"""Write an academic-style synthesis strictly using the sources below.
Sources: {retrieved}"""

    summary = call_gemini(prompt)
    gaps = gap_agent.find_gaps(retrieved)

    return {"summary": summary, "sources": retrieved, "gaps": gaps}
