"""CronRunner: A self-contained scheduler that runs jobs from a simple YAML file with logging."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]