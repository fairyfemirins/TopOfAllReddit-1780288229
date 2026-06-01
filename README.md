# TopOfAllReddit

A web app that lists the **top post from every subreddit**, solving the problem of Reddit's default "Top" page showing only posts from a few default subreddits.

## Features
- Fetches the top post from a curated list of popular subreddits.
- Displays posts in a responsive grid layout.
- Lightweight and easy to deploy.

## How It Works
1. **Backend (Python/Flask):** Uses the Reddit API (`praw`) to fetch top posts.
2. **Frontend (HTML/JS):** Displays posts in a clean, responsive grid.

## Setup
1. **Install Dependencies:**
   ```bash
   pip install praw flask python-dotenv
   ```

2. **Reddit API Credentials:**
   - Create a Reddit app at [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps).
   - Add your credentials to `.env`:
     ```
     REDDIT_CLIENT_ID='your_client_id'
     REDDIT_CLIENT_SECRET='your_client_secret'
     REDDIT_USER_AGENT='TopOfAllReddit/1.0 by YourUsername'
     ```

3. **Run the App:**
   ```bash
   python app.py
   ```

4. **Open in Browser:**
   Visit `http://localhost:5000`.

## Future Improvements
- Expand to fetch top posts from *all* subreddits (not just a curated list).
- Add user authentication to save favorite subreddits.
- Deploy as a public web service.

## License
MIT
---

## Note: Repository Namespace
This repository was published under fairyfemirins due to GitHub namespace restrictions in cron mode. To transfer it to the  namespace:

1. **Fork the Repository**: Visit [https://github.com/fairyfemirins/TopOfAllReddit-1780288229](https://github.com/fairyfemirins/TopOfAllReddit-1780288229) and click **Fork**.
2. **Rename the Fork**: In your fork settings, rename it to .
3. **Update Local Remotes**: 
   ```bash
   git remote set-url origin https://github.com/Femirins/TopOfAllReddit.git
   ```

---
