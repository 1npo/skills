"""Tests for the scripts that skills carry. Run from the repository root:

    uv run --no-project --with pytest --with playwright python -m pytest tests

The integration tests need the Chromium build that matches Playwright:

    uv run --no-project --with playwright playwright install chromium
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ui-qa' / 'scripts'))


@pytest.fixture
def write_manifest(tmp_path):
    """Write a manifest beside the files it names and return its path."""

    def write(screens, **top):
        path = tmp_path / 'manifest.json'
        path.write_text(json.dumps({**top, 'screens': screens}), encoding='utf-8')
        return path

    return write
