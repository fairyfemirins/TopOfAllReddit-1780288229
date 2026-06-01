import praw
import os
from dotenv import load_dotenv

load_dotenv()

reddit = praw.Reddit(
    client_id=os.getenv('REDDIT_CLIENT_ID'),
    client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
    user_agent=os.getenv('REDDIT_USER_AGENT')
)

# Test API connection
subreddit = reddit.subreddit('AskReddit')
top_post = next(subreddit.top(time_filter='day', limit=1))
print(f"Top post in r/AskReddit: {top_post.title}")