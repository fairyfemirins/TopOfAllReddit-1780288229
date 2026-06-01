from flask import Flask, render_template
import praw
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Initialize Reddit API
reddit = praw.Reddit(
    client_id=os.getenv('REDDIT_CLIENT_ID'),
    client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
    user_agent=os.getenv('REDDIT_USER_AGENT')
)

@app.route('/')
def index():
    # Fetch top posts from a list of popular subreddits
    subreddits = [
        'AskReddit', 'worldnews', 'funny', 'gaming', 'todayilearned',
        'science', 'movies', 'Music', 'books', 'technology'
    ]
    top_posts = []
    
    for subreddit in subreddits:
        try:
            subreddit_obj = reddit.subreddit(subreddit)
            top_post = next(subreddit_obj.top(time_filter='day', limit=1))
            top_posts.append({
                'subreddit': subreddit,
                'title': top_post.title,
                'url': top_post.url,
                'score': top_post.score,
                'author': str(top_post.author)
            })
        except Exception as e:
            print(f"Error fetching top post from {subreddit}: {e}")
    
    return render_template('index.html', posts=top_posts)

if __name__ == '__main__':
    app.run(debug=True)