import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from src.core.organizer import Organizer

logger = logging.getLogger("organizer")


class WatcherHandler(FileSystemEventHandler):
    def __init__(self, organizer: Organizer):
        self.organizer = organizer
        self.last_run = 0
        self.debounce_seconds = 2

    def on_created(self, event):
        if event.is_directory:
            return

        current_time = time.time()
        if current_time - self.last_run > self.debounce_seconds:
            logger.info(f"File created detected: {event.src_path}")
            time.sleep(1)
            self.organizer.run()
            self.last_run = current_time


class Watcher:
    def __init__(self, organizer: Organizer):
        self.organizer = organizer
        self.observer = Observer()

    def start(self):
        event_handler = WatcherHandler(self.organizer)
        self.observer.schedule(
            event_handler, str(self.organizer.source_dir), recursive=False
        )
        self.observer.start()
        logger.info(f"Watching directory: {self.organizer.source_dir}")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        self.observer.stop()
        self.observer.join()
