import shutil
import hashlib
from pathlib import Path


def get_file_hash(file_path: Path, chunk_size: int = 8192) -> str:
    """Calculates SHA256 hash of a file."""
    hasher = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()


def get_unique_path(destination: Path) -> Path:
    """Returns a unique path by appending a counter if file exists."""
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent
    counter = 1

    while True:
        new_path = parent / f"{stem}_{counter}{suffix}"
        if not new_path.exists():
            return new_path
        counter += 1


def safe_move(source: Path, destination: Path) -> Path:
    """Moves a file safely, creating parent directories."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    return shutil.move(str(source), str(destination))


def safe_copy(source: Path, destination: Path) -> Path:
    """Copies a file safely, creating parent directories."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    return shutil.copy2(str(source), str(destination))
