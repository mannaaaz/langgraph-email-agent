import streamlit as st
from agent.graph import app
from langgraph.types import Command

st.title("AI Customer Support Agent")

email = st.text_area("Customer Email")

config = {"configurable": {"thread_id": "streamlit_demo"}}

if st.button("Run Agent"):

    state = {
        "email_content": email,
        "sender_email": "customer@test.com",
        "email_id": "demo_email",
        "messages": []
    }

    result = app.invoke(state, config)

    interrupt = result.get("__interrupt__")

    if interrupt:

        st.warning("Human Review Required")

        interrupt_data = interrupt[0].value

        st.subheader("Detected Intent")
        st.write(interrupt_data["intent"])

        st.subheader("Urgency")
        st.write(interrupt_data["urgency"])

        edited_response = st.text_area(
            "Edit AI Response",
            value="We sincerely apologize for the inconvenience."
        )

        if st.button("Approve & Send"):

            human_response = Command(
                resume={
                    "approved": True,
                    "edited_response": edited_response
                }
            )

            final = app.invoke(human_response, config)

            st.success("Email Sent Successfully!")
            st.success("Response approved and sent to customer.")