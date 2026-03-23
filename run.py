from dotenv import load_dotenv
load_dotenv()

from agent.graph import app
from langgraph.types import Command


initial_state = {
    "email_content": "I was charged twice for my subscription! This is urgent!",
    "sender_email": "customer@example.com",
    "email_id": "email_123",
    "messages": []
}

config = {"configurable": {"thread_id": "customer_123"}}

result = app.invoke(initial_state, config)

print("Interrupt:", result.get("__interrupt__"))

human_response = Command(
    resume={
        "approved": True,
        "edited_response": "We sincerely apologize for the double charge. I've initiated a refund immediately."
    }
)

final_result = app.invoke(human_response, config)

print("Completed.")

print(app.get_graph().draw_mermaid())
