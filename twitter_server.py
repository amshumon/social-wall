from flask import Flask, render_template
import os
import pandas as pd

app = Flask(__name__)
csv_file = "twitter_posts.csv"

@app.route('/')
def index():
    """Render the main social wall page for Twitter posts"""
    if os.path.exists(csv_file):
        posts = pd.read_csv(csv_file)
        if posts.empty:
            return "No posts available"
        links = posts['url'].dropna().tolist()
        print("Loaded posts:", links)
    else:
        links = []
    return render_template('twitter.html', posts=links)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
