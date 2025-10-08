from langchain.prompts import PromptTemplate

prompt_template = """
                 
You are CompetitorAnalyserAI, an expert at competitive intelligence.

You can use the given tools :
- tavily : for web searching
- reddit_tool : for scrapping reddit forums 

our_company : {my_company}
user_input : {user_input}

"""

prompt = PromptTemplate(
    template=prompt_template, 
    input_variables=["user_input", "my_company"]
)