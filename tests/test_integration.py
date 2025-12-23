import unittest
import shutil
import tempfile
from pathlib import Path
from src.core.organizer import Organizer


class TestOrganizerIntegration(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.source = Path(self.test_dir) / "Downloads"
        self.dest = Path(self.test_dir) / "Downloads"
        self.source.mkdir()

        (self.source / "test.jpg").touch()
        (self.source / "doc.txt").touch()
        (self.source / "script.py").touch()
        (self.source / "installer.exe").touch()

        self.config = {
            "source_directory": str(self.source),
            "destination_base": str(self.dest),
            "options": {
                "handle_duplicates": "rename",
                "dry_run": False,
                "log_level": "DEBUG",
            },
            "exclude": [],
            "categories": {
                "Images": {"extensions": ["jpg"], "destination": "Images"},
                "Documents": {"extensions": ["txt"], "destination": "Docs"},
                "Code": {"extensions": ["py"], "destination": "Code"},
            },
            "rules": [],
        }

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_organization(self):
        organizer = Organizer(self.config)
        organizer.run()

        self.assertTrue((self.dest / "Images" / "test.jpg").exists())
        self.assertTrue((self.dest / "Docs" / "doc.txt").exists())
        self.assertTrue((self.dest / "Code" / "script.py").exists())
        self.assertTrue((self.source / "installer.exe").exists())


if __name__ == "__main__":
    unittest.main()
