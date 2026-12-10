"""
Single source of truth for everything that is "you" in this repo.

Every generator script imports from here instead of hard-coding a username, so
changing profile.json is enough to re-skin the whole profile. Environment
variables still win, which is what lets the GitHub Action override the user
without editing files.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
CONFIG_PATH = os.path.join(ROOT, "profile.json")

with open(CONFIG_PATH, encoding="utf-8") as f:
    CONFIG = json.load(f)

USERNAME = os.environ.get("GH_PROFILE_USER") or CONFIG["username"]
DISPLAY_NAME = CONFIG.get("display_name", USERNAME)
