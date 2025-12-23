import logging
from pathlib import Path
from src.utils.file_utils import safe_move, get_unique_path

logger = logging.getLogger("organizer")


class FileMover:
    def __init__(self, dry_run: bool = False, handle_duplicates: str = "rename"):
        self.dry_run = dry_run
        self.handle_duplicates = handle_duplicates

    def move(self, source: Path, destination_folder: Path) -> bool:
        """Moves file to destination folder, handling duplicates."""

        target_path = destination_folder / source.name

        if target_path.exists():
            if self.handle_duplicates == "skip":
                logger.info(f"Skipping duplicate: {source.name}")
                return False
            elif self.handle_duplicates == "overwrite":
                pass
            elif self.handle_duplicates == "rename":
                target_path = get_unique_path(target_path)

        if self.dry_run:
            logger.info(f"[DRY RUN] Move: {source} -> {target_path}")
            return True

        try:
            safe_move(source, target_path)
            logger.info(f"Moved: {source.name} -> {target_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to move {source.name}: {e}")
            return False
