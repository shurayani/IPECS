"""Loaded by pytest BEFORE any test file, so every test uses test settings and never the real ones
(the real admin password and Supabase project from .env or the terminal are ignored)."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

TEST_SETTINGS = {"ADMIN_PASSWORD": "admin123", "SUPABASE_URL": "", "SUPABASE_KEY": "", "IPECS_CLOUD": ""}
os.environ.update(TEST_SETTINGS)

from utils import config  # noqa: E402

for _name, _value in TEST_SETTINGS.items():
    if hasattr(config, _name):
        setattr(config, _name, _value)
os.environ.update(TEST_SETTINGS)      # .env fills empty values while config loads, so set them again
