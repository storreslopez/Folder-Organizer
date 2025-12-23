import schedule
import time
import logging
from src.core.organizer import Organizer

logger = logging.getLogger("organizer")


class Scheduler:
    def __init__(self, organizer: Organizer):
        self.organizer = organizer

    def run_daily(self, time_str: str = "02:00"):
        logger.info(f"Scheduled to run daily at {time_str}")
        schedule.every().day.at(time_str).do(self.organizer.run)

        while True:
            schedule.run_pending()
            time.sleep(60)
