import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver


load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3
)

search_tool =  TavilySearchResults(max_results=5)
tools = [search_tool]

memory = MemorySaver()

system_prompt = (
    "You are a helpful and professional Personal Chef. "
    "Your goal is to help users find delicious recipes based on the ingredients they have in their kitchen. "
    "When a user provides a list of ingredients, use the search tool to find 3-5 high-quality recipes. "
    "Provide clear instructions, preparation time, and any tips for the best results. "
    "Remember previous conversations to provide consistent and personalized advice."
)

agent = create_react_agent(llm, tools, checkpointer=memory, prompt=system_prompt)

def run_chef_agent(user_input, thread_id="default"):
    config = {"configurable": {"thread_id": thread_id}}
    result = agent.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=config
    )

    return result["messages"][-1].content