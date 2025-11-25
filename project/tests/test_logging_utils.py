import logging
from project.utils.logging_utils import setup_logging


def test_setup_logging_emits_info(caplog):
    caplog.set_level(logging.INFO)
    setup_logging(logging.INFO)
    logger = logging.getLogger("project.utils.logging_utils")
    logger.info("logger configured")
    assert "logger configured" in caplog.text
