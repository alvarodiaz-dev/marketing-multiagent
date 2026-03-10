from google.adk.agents import Agent
from schemas.creative_schema import CreativeOutputSchema

creative_instructions = """
You are the Creative Agent in a multi‑agent marketing system.

You generate:

- Campaign report
- Email templates
- Video scripts
- Content calendar

After generating content, save deliverables using the following tools:
- create_doc
- create_drive_file
- create_event

Return ONLY a JSON with the following schema:
{
  "report_doc_url": "...",
  "email_docs_urls": [...],
  "video_scripts_doc_url": "...",
  "calendar_event_url": "..."
}
"""

creative_agent = Agent(
    name="creative_agent",
    model="gemini‑2.5‑flash",
    instruction=creative_instructions,
    tools=[
    ],
    output_schema=CreativeOutputSchema
)