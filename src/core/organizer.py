from pathlib import Path
from typing import Dict
from .file_scanner import FileScanner
from .rule_engine import RuleEngine
from .file_mover import FileMover
from src.utils.logger import setup_logger


class Organizer:
    def __init__(self, config: Dict):
        self.config = config
        self.source_dir = Path(config["source_directory"])
        self.dest_base = Path(config["destination_base"])
        self.logger = setup_logger(
            log_file=Path("logs/organizer.log"), level=config["options"]["log_level"]
        )

        self.scanner = FileScanner(self.source_dir, config.get("exclude"))
        self.rule_engine = RuleEngine(config)
        self.file_mover = FileMover(
            dry_run=config["options"]["dry_run"],
            handle_duplicates=config["options"]["handle_duplicates"],
        )

    def run(self):
        """Executes the organization process."""
        self.logger.info("Starting organization...")
        files = list(self.scanner.scan())

        if not files:
            self.logger.info("No files found to organize.")
            return

        for file_info in files:
            destination_folder_name = self.rule_engine.evaluate(file_info)

            if destination_folder_name:
                destination_path = self.dest_base / destination_folder_name
                self.file_mover.move(file_info.path, destination_path)
            else:
                self.logger.debug(f"No rule matched for {file_info.name}, skipping.")

        self.logger.info("Organization completed.")
