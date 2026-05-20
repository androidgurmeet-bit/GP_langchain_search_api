from dotenv import load_dotenv
from regex import search
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
#from tavily import TavilyClient
from langchain_tavily import TavilySearch

#tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that search over internet

#     Args:
#         query (str): The query to search for.

#     Returns:
#         str: The search results.                    
#     """ 
#     print(f"Searching for: {query}")
    
#     return TavilySearch(query = query)
    
#llm = ChatOpenAI()

llm = ChatOllama(model="mistral", temperature=0.1)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-search-agent!")
    result = agent.invoke({"messages": 
        [HumanMessage(content="search for 10 top most product based company an AI Engineer using langchain in India or Delhi NCR location on LinkedIn and list their details?")]})
    print(result)

if __name__ == "__main__":
    main()

