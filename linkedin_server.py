import os
import logging
from flask import Flask, render_template
from post_scheduler import PostScheduler
from linkedin_handler import LinkedInHandler
import pandas as pd

# Configure logging
# logging.basicConfig(level=logging.DEBUG)
# logger = logging.getLogger(__name__)

app = Flask(__name__)
csv_file = "linkedin_posts.csv"
# Initialize LinkedIn handler
# linkedin_handler = LinkedInHandler()

# # Initialize and start the post scheduler
# scheduler = PostScheduler(linkedin_handler)
# scheduler.start()  


@app.route('/')
def index():
    """Render the main social wall page"""
    if os.path.exists(csv_file):
        posts = pd.read_csv(csv_file)
        if posts.empty:  # Ensure file is not empty
            return []
        links = posts['url'].dropna().tolist()  # Drop NaN values just in case
        print("Loaded posts:", links)  # Debugging statement       
    if not links:
        print("No posts available to display.")    
    return render_template('index.html', posts=links)


# @app.route('/api/posts')
# def get_posts():
#     """API endpoint to get latest posts"""
#     posts = linkedin_handler.get_cached_posts()
#     return {'posts': posts}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
