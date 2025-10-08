import os
from dotenv import load_dotenv

load_dotenv()

google_api_key = os.getenv("LLM_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

hf_token = os.getenv("HF_TOKEN")

reddit_client_id = os.getenv("REDDIT_CLIENT_ID")
reddit_client_secret = os.getenv("REDDIT_CLIENT_SECRET")