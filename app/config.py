from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):
	app_name: str = "Taskflow API"
	app_version: str = "0.4.0"
	app_environment: Literal[
		"development", "testing", "production"
	] = "development"

	log_level: Literal[
		"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
	] = "INFO"

	db_host: str
	db_port: int = Field(default=5432, ge=1,le=65535)
	db_name: str
	db_user: str
	db_password: SecretStr
	
	model_config = SettingsConfigDict(
		env_file=PROJECT_ROOT / ".env",
		env_file_encoding="utf-8",
		extra="ignore",
	)

settings = Settings()
