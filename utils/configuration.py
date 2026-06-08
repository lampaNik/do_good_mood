import json
from functools import lru_cache
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIGURATION_DIR = PROJECT_ROOT / "configuration"
APP_SETTINGS_PATH = CONFIGURATION_DIR / "app_settings.json"
BOT_SPEECH_SETTINGS_PATH = CONFIGURATION_DIR / "bot_speech_settings.json"


@lru_cache
def _load_json(file_path: Path) -> dict[str, Any]:
    with open(file_path, "r", encoding="utf-8") as settings_file:
        return json.load(settings_file)


@lru_cache
def _load_text(file_path: Path) -> str:
    with open(file_path, "r", encoding="utf-8") as text_file:
        return text_file.read().strip()


def _get_nested_value(settings: dict[str, Any], key: str) -> Any:
    value: Any = settings
    for key_part in key.split("."):
        value = value[key_part]
    return value


def _resolve_file_reference(value: Any) -> Any:
    if isinstance(value, dict) and "file" in value:
        return _load_text(CONFIGURATION_DIR / value["file"])
    return value


def get_app_setting(key: str) -> Any:
    return _get_nested_value(_load_json(APP_SETTINGS_PATH), key)


def get_bot_speech(key: str) -> Any:
    value = _get_nested_value(_load_json(BOT_SPEECH_SETTINGS_PATH), key)
    return _resolve_file_reference(value)
