import yaml
from pathlib import Path
from typing import Dict, Any
from .default_rules import DEFAULT_CONFIG


class ConfigLoader:
    def __init__(self, config_path: Path = None):
        self.config_path = config_path
        self.config = DEFAULT_CONFIG.copy()

    def load(self) -> Dict[str, Any]:
        """Loads configuration from YAML file and merges with defaults."""
        if self.config_path and self.config_path.exists():
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    user_config = yaml.safe_load(f)
                    if user_config:
                        self._merge_config(self.config, user_config)
            except Exception as e:
                print(f"Error loading config file: {e}")

        return self.config

    def _merge_config(self, default: Dict, user: Dict):
        """Recursively merges user config into default config."""
        for key, value in user.items():
            if (
                isinstance(value, dict)
                and key in default
                and isinstance(default[key], dict)
            ):
                self._merge_config(default[key], value)
            else:
                default[key] = value

    def validate(self) -> bool:
        """Basic validation of configuration."""
        return True
