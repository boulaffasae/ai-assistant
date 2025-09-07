from typing import List

import streamlit as st
import time

from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from req import APIClient

api = APIClient()

@tool
def pm_install(modules: List[str]) -> str:
    """Enable one or more modules."""
    res = api.post(f"/pm/enable", { "modules": ",".join(modules) })
    return res

tools = [pm_install]

llm = ChatOllama(
    model="gpt-oss:20b",
    validate_model_on_init=True,
    temperature=0,
).bind_tools([pm_install])

st.write("Drupal AI Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Let's start chatting! 👇"}]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        # Could you install the 'ban' module using a tool?
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        result = llm.invoke(prompt)

        # Print the tool results
        if isinstance(result, AIMessage) and result.tool_calls:
            tool_name_to_tool = {tool.name: tool for tool in tools}

            for call in result.tool_calls:
                requested_tool = tool_name_to_tool[call["name"]]
                data = requested_tool.invoke(call["args"])
                assistant_response = data['content']


        # Simulate stream of response with milliseconds delay
        for chunk in assistant_response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            # Add a blinking cursor to simulate typing
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
