from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Generator


@dataclass
class FileInfo:
    path: Path
    name: str
    extension: str
    size: int
    created_date: datetime
    modified_date: datetime


class FileScanner:
    def __init__(self, source_dir: Path, exclude_patterns: List[str] = None):
        self.source_dir = source_dir
        self.exclude_patterns = exclude_patterns or []

    def scan(self) -> Generator[FileInfo, None, None]:
        """Scans the source directory and yields FileInfo objects."""
        if not self.source_dir.exists():
            return

        for entry in self.source_dir.iterdir():
            if entry.is_file():
                if self._should_exclude(entry):
                    continue

                stat = entry.stat()
                yield FileInfo(
                    path=entry,
                    name=entry.name,
                    extension=entry.suffix.lower().lstrip("."),
                    size=stat.st_size,
                    created_date=datetime.fromtimestamp(stat.st_ctime),
                    modified_date=datetime.fromtimestamp(stat.st_mtime),
                )

    def _should_exclude(self, path: Path) -> bool:
        """Checks if a file matches any exclude pattern."""
        for pattern in self.exclude_patterns:
            if path.match(pattern):
                return True
        return False
