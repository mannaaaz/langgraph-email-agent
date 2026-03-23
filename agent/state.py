from typing import TypedDict, Literal, Optional

class EmailClassification(TypedDict):
    intent: Literal["question", "bug", "billing", "feature", "complex"]
    urgency: Literal["low", "medium", "high", "critical"]
    topic: str
    summary: str

# shared memory: a notebook that every node can read and write to. 
class EmailAgentState(TypedDict):
    email_content: str
    sender_email: str
    email_id: str

    classification: Optional[EmailClassification]
    search_results: Optional[list[str]]
    customer_history: Optional[dict]

    draft_response: Optional[str]
    messages: Optional[list[str]]