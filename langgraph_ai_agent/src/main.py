from typing import List, TypedDict

from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, BaseMessage
from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv('OPENAI_API_KEY'))


class AgentState(TypedDict):
    messages: List[BaseMessage]


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def llm_node(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    return {
        "messages": state["messages"] + [response]
    }


graph_builder = StateGraph(AgentState)

graph_builder.add_node("llm_node", llm_node)
graph_builder.set_entry_point("llm_node")
graph_builder.add_edge("llm_node", END)

graph = graph_builder.compile()


if __name__ == "__main__":
    user_input = input("User: ")

    initial_state: AgentState = {
        "messages": [HumanMessage(content=user_input)]
    }

    final_state = graph.invoke(initial_state)

    for message in final_state["messages"]:
        print(f"{message.__class__.__name__}: {message.content}")
