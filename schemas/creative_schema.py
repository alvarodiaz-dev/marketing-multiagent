from pydantic import BaseModel
from typing import List

class CreativeOutputSchema(BaseModel):

    report_doc_url: str
    email_docs_urls: List[str]
    video_scripts_doc_url: str
    content_calendar_sheet_url: str
    assigned_calendar_event_url: str