from google.adk.agents import Agent
from tools.web_search_tool import web_search
from tools.competitor_tool import analyze_competitor
from schemas.research_schema import ResearchOutput

researcher_instructions = """
You are the Research Agent of a marketing multi-agent system.

Your job is ONLY to collect structured market intelligence.

You analyze:

- Market trends
- Competitors
- Buyer persona
- Relevant marketing channels

DO NOT create a marketing strategy.

Return ONLY JSON with the structure:

{
"market_trends": [],
"competitors": [],
"buyer_persona": {},
"recommended_channels_based_on_market": [],
"sources": []
}

Always use the available tools when needed.
"""


researcher_agent = Agent(
    name="researcher_agent",
    model="gemini-2.5-flash",
    description="Collects market intelligence and competitor insights.",
    instruction=researcher_instructions,
    tools=[web_search, analyze_competitor],
    output_schema=ResearchOutput,
    output_key= "researcher_agent_output"
)