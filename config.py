import json
import os

_CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")

if os.path.exists(_CONFIG_PATH):
    with open(_CONFIG_PATH) as f:
        _config = json.load(f)
else:
    _config = {}

OPENAI_API_KEY  = os.environ.get("OPENAI_API_KEY", _config.get("OPENAI_API_KEY"))
OPENAI_BASE_URL = os.environ.get("OPENAI_BASE_URL", _config.get("OPENAI_BASE_URL"))
