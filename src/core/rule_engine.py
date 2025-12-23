from typing import Dict, Optional
from .file_scanner import FileInfo
from datetime import datetime


class RuleEngine:
    def __init__(self, config: Dict):
        self.config = config
        self.categories = config.get("categories", {})
        self.rules = sorted(
            config.get("rules", []), key=lambda x: x.get("priority", 0), reverse=True
        )

    def evaluate(self, file_info: FileInfo) -> Optional[str]:
        """Determines the destination folder for a file based on config."""

        for rule in self.rules:
            if self._matches_conditions(file_info, rule.get("conditions", {})):
                return rule.get("destination")

        for category_name, category_data in self.categories.items():
            if file_info.extension in category_data.get("extensions", []):
                return category_data.get("destination")

        return None

    def _matches_conditions(self, file_info: FileInfo, conditions: Dict) -> bool:
        """Checks if file matches a set of conditions."""

        if "age_days" in conditions:
            days_old = (datetime.now() - file_info.modified_date).days
            if days_old < conditions["age_days"]:
                return False

        if "min_size_mb" in conditions:
            size_mb = file_info.size / (1024 * 1024)
            if size_mb < conditions["min_size_mb"]:
                return False

        if "max_size_mb" in conditions:
            size_mb = file_info.size / (1024 * 1024)
            if size_mb > conditions["max_size_mb"]:
                return False

        if "extensions" in conditions:
            if file_info.extension not in conditions["extensions"]:
                return False

        if "name_contains" in conditions:
            if conditions["name_contains"] not in file_info.name:
                return False

        return True
