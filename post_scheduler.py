from apscheduler.schedulers.background import BackgroundScheduler
import logging

class PostScheduler:
    def __init__(self, linkedin_handler):
        self.linkedin_handler = linkedin_handler
        self.scheduler = BackgroundScheduler()
        self.logger = logging.getLogger(__name__)

    def start(self):
        """Start the scheduler"""
        try:
            # Schedule post fetching every 30 minutes
            self.scheduler.add_job(
                self.linkedin_handler.fetch_posts,
                'interval',
                minutes=1,
                id='fetch_posts'
            )
            
            # Initial fetch
            self.linkedin_handler.fetch_posts()
            
            # Start the scheduler
            self.scheduler.start()
            print("Post scheduler started successfully")
            
        except Exception as e:
            print(f"Error starting scheduler: {str(e)}")

    def stop(self):
        """Stop the scheduler"""
        self.scheduler.shutdown()
