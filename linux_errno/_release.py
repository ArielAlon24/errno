"""Supported mainline kernel releases."""

import re

Release = tuple[int, int]
LAST_MINOR = {3: 19, 4: 20, 5: 19, 6: 18}
LATEST = "6.18"


def parse_release(version: str) -> Release:
    """Normalize optional v prefixes and ignore stable patch numbers."""
    match = re.fullmatch(r"v?([0-9]+)\.([0-9]+)(?:\.[0-9]+)?", version)
    if match:
        major, minor = map(int, match.groups())
        if minor <= LAST_MINOR.get(major, -1):
            return major, minor
    raise ValueError(
        f"Expected a Linux release from 3.0 through {LATEST}, got {version!r}"
    )
