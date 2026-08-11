import json
import os

_CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")

with open(_CONFIG_PATH) as f:
    _config = json.load(f)

OPENAI_API_KEY  = _config["OPENAI_API_KEY"]
OPENAI_BASE_URL = _config["OPENAI_BASE_URL"]
