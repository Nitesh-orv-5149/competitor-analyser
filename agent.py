from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from langchain_core.rate_limiters import InMemoryRateLimiter

from config.my_company import my_company
from config.web_search import tavily
from tools.reddit import reddit_tool

from prompt import prompt
from config.keys import google_api_key, hf_token

rate_limiter = InMemoryRateLimiter(
    requests_per_second=8/60,
    check_every_n_seconds=0.1,
    max_bucket_size=5
)

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=google_api_key,
#     temperature=0.2,
#     max_tokens=300,
#     rate_limiter=rate_limiter
# )

llm = ChatOpenAI(
    api_key = hf_token,
    model = "openai/gpt-oss-20b:fireworks-ai",
    openai_api_base="https://router.huggingface.co/v1",
    temperature = 0.2,
    max_tokens = 300
)

memory = ConversationBufferMemory()

tools = [tavily, reddit_tool]

agent = initialize_agent(
    tools=tools, 
    llm=llm, 
    memory=memory,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
    handle_parsing_errors=True,
    agent_kwargs={"prompt" : prompt},
)

while True:
    user_input = input("YOU : ")
    
    if user_input.lower() in ["exit", "quit"]:
        break
    
    formated_prompt = prompt.format(
        user_input=user_input,
        my_company=my_company
    )
    
    response = agent.invoke(formated_prompt)
    print(f"AI : {response['output']}")
