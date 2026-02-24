import os
import pandas as pd
import requests
from bs4 import BeautifulSoup
from flask import Flask, render_template

app = Flask(__name__)
csv_file = "instagram_posts.csv"

def get_instagram_thumbnail(url):
    """Fetch the Instagram post's thumbnail from Open Graph metadata."""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            og_image = soup.find("meta", property="og:image")
            if og_image:
                return og_image["content"]
    except Exception as e:
        print("Error fetching thumbnail:", e)
    return "static/default_thumbnail.jpg"  # Fallback image

@app.route('/')
def index():
    """Render the main social wall page with Instagram embedded posts"""
    if os.path.exists(csv_file):
        posts = pd.read_csv(csv_file)
        if posts.empty:
            return render_template('index.html', posts=[])

        posts_data = [{"embed_url": url} for url in posts['url'].dropna().tolist()]

    return render_template('insta.html', posts=posts_data)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
