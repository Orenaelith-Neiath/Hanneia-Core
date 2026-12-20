# tests\unit\core\test_logging.py

import logging

from _pytest.logging import LogCaptureFixture
from pytest import MonkeyPatch

from hanneia_core.core.config import get_settings
from hanneia_core.core.logging import get_logger, setup_logging


def test_get_logger_returns_logger() -> None:
    logger = get_logger("hanneia_test")

    assert isinstance(logger, logging.Logger)


def test_get_logger_preserves_name() -> None:
    logger = get_logger("hanneia_test.module")

    assert logger.name == "hanneia_test.module"


def test_get_logger_reuses_existing_logger() -> None:
    first = get_logger("hanneia_test.reusable")
    second = get_logger("hanneia_test.reusable")

    assert first is second


def test_setup_logging_uses_configured_level(
    monkeypatch: MonkeyPatch,
) -> None:
    monkeypatch.setenv("HANNEIA_DATABASE_PASSWORD", "test-password")
    monkeypatch.setenv("HANNEIA_LOG_LEVEL", "DEBUG")

    get_settings.cache_clear()

    try:
        setup_logging()

        root_logger = logging.getLogger()

        assert root_logger.level == logging.DEBUG

    finally:
        get_settings.cache_clear()


def test_logger_emits_messages(caplog: LogCaptureFixture) -> None:
    logger = get_logger("hanneia_test.messages")

    with caplog.at_level(logging.INFO, logger="hanneia_test.messages"):
        logger.info("Hanneia logging test")

    assert "Hanneia logging test" in caplog.text
    assert "hanneia_test.messages" in caplog.text
