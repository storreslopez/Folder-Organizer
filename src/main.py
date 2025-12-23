import typer
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.config.config_loader import ConfigLoader
from src.core.organizer import Organizer
from src.automation.watcher import Watcher
from src.automation.scheduler import Scheduler as JobScheduler

app = typer.Typer(help="Download Organizer CLI")


@app.command()
def run(
    config: Path = typer.Option(None, "--config", "-c", help="Path to config file"),
    dry_run: bool = typer.Option(
        False, "--dry-run", help="Simulate moves without executing"
    ),
    watch: bool = typer.Option(False, "--watch", "-w", help="Run in watch mode"),
    schedule_time: str = typer.Option(
        None, "--schedule", "-s", help="Schedule daily run at HH:MM"
    ),
):
    """
    Organizes files in your configured source directory.
    """
    loader = ConfigLoader(config)
    cfg = loader.load()

    # Override config with CLI flags
    if dry_run:
        cfg["options"]["dry_run"] = True

    organizer = Organizer(cfg)

    if schedule_time:
        scheduler = JobScheduler(organizer)
        scheduler.run_daily(schedule_time)
        return

    if watch:
        watcher = Watcher(organizer)
        watcher.start()
        return

    organizer.run()


if __name__ == "__main__":
    app()
