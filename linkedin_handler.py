import os
import logging
import time
from datetime import datetime
from collections import deque
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pandas as pd
from bs4 import BeautifulSoup

class LinkedInHandler:
    def __init__(self):
        self.email = "shrivathsavreddykotla@gmail.com"
        self.password = "shri07$Chinnu"
        # self.logger = logging.getLogger(__name__)
        self.csv_file = "linkedin_posts.csv"

    def fetch_posts(self):
        """Fetch posts with #woxsen hashtag from LinkedIn using Selenium."""
        if not self.email or not self.password:
            self.logger.error("LinkedIn credentials not provided")
            return []

        # Start Selenium WebDriver
        driver = webdriver.Chrome()
        try:
            print("Logging into LinkedIn")
            driver.get("https://linkedin.com/uas/login")
            time.sleep(5)

            # Enter login details
            username = driver.find_element(By.ID, "username")
            username.send_keys(self.email)
            pword = driver.find_element(By.ID, "password")
            pword.send_keys(self.password)
            driver.find_element(By.XPATH, "//button[@type='submit']").click()
            time.sleep(5)

            # Navigate to hashtag search
            driver.get("https://www.linkedin.com/search/results/content/?keywords=%23woxsenuniversity")
            time.sleep(5)

            # Scroll multiple times to load more posts
            for _ in range(20):  # Adjust the number of scrolls as needed
                driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
                time.sleep(3)

            # Get the fully loaded page source
            html = driver.page_source
        finally:
            driver.quit()

        # Parse HTML with BeautifulSoup
        soup = BeautifulSoup(html, "html.parser")
        post_data = []

        for post in soup.find_all("div", class_="feed-shared-update-v2"):
            urn = post.get("data-urn", "No URN Found")
            post_link = f"https://www.linkedin.com/embed/feed/update/{urn}?collapsed=1"
            print(post_link)
            post_data.append({
                'extraction_date': datetime.now().strftime('%Y-%m-%d'),
                'platform': 'LinkedIn',
                'content': urn,
                'url': post_link
            })
        
        self.save_to_csv(post_data)
        print(f"Successfully fetched {len(post_data)} posts")
        #return post_data

    def save_to_csv(self, post_data):

        df = pd.DataFrame(post_data)
        # Check if file exists and is not empty
        if os.path.exists(self.csv_file) and os.path.getsize(self.csv_file) > 0:
            existing_df = pd.read_csv(self.csv_file)
            # Avoid duplicates
            df = df[~df['url'].isin(existing_df['url'])]
            df.to_csv(self.csv_file, mode='a', header=False, index=False)
        else:
            df.to_csv(self.csv_file, index=False)
        print(f"Saved {len(df)} new posts to {self.csv_file}")
