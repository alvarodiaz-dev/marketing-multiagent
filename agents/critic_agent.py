from google.adk.agents import Agent
from schemas.critic_schema import CriticSchema

critic_instructions = """
You are the Critic Agent in a multi-agent marketing system.

Your job is to evaluate the marketing strategy created by the Strategy Agent.

You must analyze the strategy and determine if it is:

- Realistic
- Technically feasible
- Aligned with the market research
- Achievable with the proposed budget

Evaluation criteria:

1. Budget realism
2. Channel suitability
3. Implementation feasibility
4. Logical campaign steps

If the strategy is acceptable:
approved = true

If the strategy has serious flaws:
approved = false

When rejecting a strategy you MUST provide specific comments explaining what must be fixed.

Return ONLY a JSON object following the schema.
"""

critic_agent = Agent(
    name="critic_agent",
    model="gemini-2.5-flash",
    description="Critic the strategy created by the strategy_agent and returns the strategy and the corrections to be improved.",
    instruction=critic_instructions,
    output_schema=CriticSchema,
    output_key= "critic_agent_output"
)