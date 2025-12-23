from pathlib import Path

DEFAULT_CONFIG = {
    "source_directory": str(Path.home() / "Downloads"),
    "destination_base": str(Path.home() / "Downloads"),
    "options": {
        "handle_duplicates": "rename",
        "create_date_subfolders": False,
        "dry_run": False,
        "log_level": "INFO",
    },
    "exclude": ["*.tmp", "*.crdownload", ".DS_Store", "desktop.ini", "*.part"],
    "categories": {
        "Images": {
            "extensions": [
                "jpg",
                "jpeg",
                "png",
                "gif",
                "svg",
                "webp",
                "bmp",
                "tiff",
                "heic",
                "ico",
            ],
            "destination": "Images",
        },
        "Videos": {
            "extensions": ["mp4", "avi", "mov", "mkv", "wmv", "flv", "webm", "m4v"],
            "destination": "Videos",
        },
        "Documents": {
            "extensions": [
                "pdf",
                "doc",
                "docx",
                "txt",
                "md",
                "csv",
                "xlsx",
                "xls",
                "pptx",
                "odt",
                "xopp",
            ],
            "destination": "Documents",
        },
        "Audio": {
            "extensions": ["mp3", "wav", "aac", "flac", "ogg", "m4a"],
            "destination": "Audio",
        },
        "Archives": {
            "extensions": ["zip", "rar", "7z", "tar", "gz", "iso"],
            "destination": "Archives",
        },
        "Executables": {
            "extensions": ["exe", "msi", "bat", "sh", "app", "dmg", "pkg"],
            "destination": "Executables",
        },
        "Code": {
            "extensions": [
                "py",
                "js",
                "ts",
                "html",
                "css",
                "cpp",
                "c",
                "java",
                "cs",
                "php",
                "rb",
                "go",
                "rs",
                "lua",
                "sql",
                "json",
                "xml",
                "yaml",
                "yml",
            ],
            "destination": "Code",
        },
    },
    "rules": [
        {
            "name": "Old Installers",
            "priority": 10,
            "conditions": {"age_days": 90, "extensions": ["exe", "msi", "dmg"]},
            "destination": "Old_Installers",
        }
    ],
}
