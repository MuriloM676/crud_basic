from __future__ import annotations

import logging
from logging.config import dictConfig


class RequestIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = getattr(record, "request_id", "-")
        return True


def configure_logging(level: str = "INFO") -> None:
    dictConfig(
        {
            "version": 1,
            "formatters": {
                "default": {
                    "format": "%(asctime)s %(levelname)s %(name)s %(message)s request_id=%(request_id)s",
                }
            },
            "handlers": {
                "wsgi": {
                    "class": "logging.StreamHandler",
                    "formatter": "default",
                    "filters": ["request_id"],
                }
            },
            "filters": {"request_id": {"()": RequestIdFilter}},
            "root": {"level": level, "handlers": ["wsgi"]},
        }
    )

    logging.getLogger("werkzeug").setLevel(level)
