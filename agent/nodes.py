from dotenv import load_dotenv
load_dotenv()

from typing import Literal
from langgraph.types import Command, interrupt
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from .state import EmailAgentState, EmailClassification

llm = ChatOpenAI(model="gpt-4o-mini")


def read_email(state: EmailAgentState) -> dict:
    return {
        "messages": [HumanMessage(content=f"Processing email: {state['email_content']}")]
    }


def classify_intent(
    state: EmailAgentState
) -> Command[
    Literal["search_documentation", "human_review", "draft_response", "bug_tracking"]
]:

    structured_llm = llm.with_structured_output(EmailClassification)

    classification_prompt = f"""
    Analyze this customer email and classify it:

    Email: {state['email_content']}
    From: {state['sender_email']}

    Provide classification including intent, urgency, topic, and summary.
    """

    classification = structured_llm.invoke(classification_prompt)

    if classification['intent'] == 'billing' or classification['urgency'] == 'critical':
        goto = "human_review"
    elif classification['intent'] in ['question', 'feature']:
        goto = "search_documentation"
    elif classification['intent'] == 'bug':
        goto = "bug_tracking"
    else:
        goto = "draft_response"

    return Command(
        update={"classification": classification},
        goto=goto
    )


def search_documentation(
    state: EmailAgentState
) -> Command[Literal["draft_response"]]:

    classification = state.get("classification", {})
    query = f"{classification.get('intent', '')} {classification.get('topic', '')}"

    search_results = [
        "Reset password via Settings > Security > Change Password",
        "Refunds processed within 3–5 business days"
    ]

    return Command(
        update={"search_results": search_results},
        goto="draft_response"
    )

def bug_tracking(
    state: EmailAgentState
) -> Command[Literal["draft_response"]]:

    ticket_id = "BUG-12345"

    return Command(
        update={"search_results": [f"Bug ticket {ticket_id} created"]},
        goto="draft_response"
    )


def draft_response(
    state: EmailAgentState
) -> Command[Literal["human_review", "send_reply"]]:

    classification = state.get("classification", {})

    context_sections = []

    if state.get("search_results"):
        formatted_docs = "\n".join([f"- {doc}" for doc in state["search_results"]])
        context_sections.append(f"Relevant documentation:\n{formatted_docs}")

    draft_prompt = f"""
    Draft a response to this customer email:
    {state['email_content']}

    Email intent: {classification.get('intent')}
    Urgency level: {classification.get('urgency')}

    {chr(10).join(context_sections)}

    Guidelines:
    - Be professional and helpful
    - Address their specific concern
    """

    response = llm.invoke(draft_prompt)

    needs_review = (
        classification.get("urgency") in ["high", "critical"]
        or classification.get("intent") == "complex"
    )

    goto = "human_review" if needs_review else "send_reply"

    return Command(
        update={"draft_response": response.content},
        goto=goto
    )

def human_review(
    state: EmailAgentState
) -> Command[Literal["send_reply", "__end__"]]:

    human_decision = interrupt({
        "email_id": state.get("email_id"),
        "original_email": state.get("email_content"),
        "draft_response": state.get("draft_response"),
        "urgency": state.get("classification", {}).get("urgency"),
        "intent": state.get("classification", {}).get("intent"),
        "action": "Please review and approve/edit this response"
    })

    if human_decision.get("approved"):
        return Command(
    update={
        "draft_response": human_decision.get(
            "edited_response",
            state.get("draft_response")
        )
    },
    goto="send_reply"
)
    else:
        return Command(update={}, goto="__end__")
    

def send_reply(state: EmailAgentState):
    print("\n=== SENDING EMAIL ===\n")
    print(state["draft_response"])
    return {}