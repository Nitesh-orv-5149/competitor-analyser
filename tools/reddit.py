import praw

from langchain.tools import Tool

from config.keys import reddit_client_id, reddit_client_secret

reddit = praw.Reddit(
    client_id=reddit_client_id,
    client_secret=reddit_client_secret,
    user_agent="Competitor agent"
)

def reddit_search(query: str):
    results = []
    for submission in reddit.subreddit("all").search(query, limit=10):
        results.append(f"{submission.title} - {submission.url}")
    return results


reddit_tool = Tool(
    name="reddit scrapper",
    func=reddit_search,
    description="scrape reddit posts to analyse the competitors"
)