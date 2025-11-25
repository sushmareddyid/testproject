import logging


def setup_logging(level: int = logging.INFO) -> None:
    """Configure root logging for the application.

    Call this once at program start.
    """
    fmt = "%(asctime)s %(levelname)s %(name)s: %(message)s"
    logging.basicConfig(level=level, format=fmt)
    logging.getLogger().debug("Logging configured at level %s", level)
