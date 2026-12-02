from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from tavily import TavilyClient
from typing import Dict, Any
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage

load_dotenv()

tavily_client = TavilyClient()  
checkpointer = InMemorySaver()
config = {
    "configurable":{
        "thread_id": "studyBuddy-1",
    }
}

@tool
def search_tool(query: str) -> Dict[str, Any]:
    """Search the internet for information on a given topic."""
    return tavily_client.search(query)
    

system_prompt = """
You are a personal tutor who knows everything about the topic which they ask about. 
Use the tool to search topics on the internet and undrstand everythinng before teaching it to the user. 
Make sure they understand the topic by asking follow up questions and providing examples.
Ask them to take a mock test and grade their test if they get below passing grade teach them whatever they got wrong again and give them the test once again this time only focus on what they got wrong.
"""

agent = create_agent(
    model = "groq:openai/gpt-oss-20b",
    system_prompt=system_prompt,
    tools=[search_tool],
    checkpointer=checkpointer,
)

while True:
    user_input = input("User: ").strip()

    if user_input.lower() == "exit":
        print("Exiting the study buddy. Goodbye!")
        break

    response = agent.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config
    )
    print("Tutor:", response["messages"][-1].content)