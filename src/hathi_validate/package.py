"""Package related stuff."""

import os
from collections.abc import Iterator


def get_dirs(root: str) -> Iterator[str]:
    """Iterate over subdirectories."""
    for item in os.scandir(root):
        if item.is_dir():
            yield item.path
