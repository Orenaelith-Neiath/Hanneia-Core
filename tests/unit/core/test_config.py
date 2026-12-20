# tests\unit\core\test_config.py

from pathlib import Path

import pytest
from pydantic import ValidationError
from pytest import MonkeyPatch

from hanneia_core.core.config import Settings, get_settings


@pytest.fixture(autouse=True)
def isolate_env_file(
    monkeypatch: MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.chdir(tmp_path)


def test_settings_defaults(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("HANNEIA_APP_NAME", raising=False)
    monkeypatch.delenv("HANNEIA_ENVIRONMENT", raising=False)
    monkeypatch.delenv("HANNEIA_DEBUG", raising=False)
    monkeypatch.delenv("HANNEIA_LOG_LEVEL", raising=False)
    monkeypatch.delenv("HANNEIA_API_PORT", raising=False)

    settings = Settings(database_password="test-password")

    assert settings.app_name == "Hanneia-Core"
    assert settings.environment == "development"
    assert settings.debug is False
    assert settings.log_level == "INFO"
    assert settings.api_port == 8000


def test_settings_reads_environment_variables(
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.setenv("HANNEIA_APP_NAME", "Hanneia-Test")
    monkeypatch.setenv("HANNEIA_API_PORT", "9000")

    settings = Settings(database_password="test-password")

    assert settings.app_name == "Hanneia-Test"
    assert settings.api_port == 9000


def test_settings_converts_environment_types(
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.setenv("HANNEIA_DEBUG", "true")

    settings = Settings(database_password="test-password")

    assert settings.debug is True


def test_settings_rejects_invalid_api_port() -> None:
    with pytest.raises(ValidationError):
        Settings(
            database_password="test-password",
            api_port=70000,
        )


def test_settings_requires_database_password(
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.delenv("HANNEIA_DATABASE_PASSWORD", raising=False)

    with pytest.raises(ValidationError):
        Settings.model_validate({})


def test_get_settings_returns_cached_instance(
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.setenv("HANNEIA_DATABASE_PASSWORD", "test-password")

    get_settings.cache_clear()

    first = get_settings()
    second = get_settings()

    assert first is second

    get_settings.cache_clear()
