from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain.tools import Tool

load_dotenv()

tavily_search = TavilySearch(
    max_results = 5,
    include_answer = True
)

tavily = Tool(
    name= "web_search",
    func= lambda query:tavily_search.invoke({"query" : query})["answer"],
    description= "use this tool to do web scrapping"
)