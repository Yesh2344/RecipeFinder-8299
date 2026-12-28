import yaml
from pathlib import Path
from typing import Any, Dict

from pydantic import BaseSettings, Field, ValidationError
from dotenv import load_dotenv

# Load .env file automatically
load_dotenv()


class Settings(BaseSettings):
    """
    Settings loaded from environment variables and optionally overridden by a YAML file.
    """

    api_key: str = Field(..., env="API_KEY")
    api_url: str = Field(..., env="API_URL")
    timeout: int = Field(10, env="TIMEOUT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def load_config(path: str = "config.yaml") -> Settings:
    """
    Load configuration from a YAML file and merge it with environment variables.

    Parameters
    ----------
    path: str
        Path to the YAML configuration file.

    Returns
    -------
    Settings
        A fully populated Settings instance.
    """
    yaml_data: Dict[str, Any] = {}
    yaml_path = Path(path)
    if yaml_path.is_file():
        with yaml_path.open("r", encoding="utf-8") as f:
            yaml_data = yaml.safe_load(f) or {}

    try:
        return Settings(**yaml_data)
    except ValidationError as exc:
        raise RuntimeError("Invalid configuration") from exc