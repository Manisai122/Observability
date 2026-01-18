import logging
from pythonjsonlogger import jsonlogger
from observability.context import get_correlation_id

class CorrelationIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "correlation_id") or not record.correlation_id:
            record.correlation_id = get_correlation_id()
        return True

def configure_json_logging(log_file_path: str, logger_name="app") -> None:
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.INFO)
    logger.propagate = False

    fmt = jsonlogger.JsonFormatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s %(correlation_id)s %(event)s "
        "%(method)s %(path)s %(status_code)s %(duration_ms)s %(request_body)s %(response)s %(error)s"
    )

    fh = logging.FileHandler(log_file_path)
    fh.setFormatter(fmt)
    fh.addFilter(CorrelationIdFilter())

    logger.handlers = [fh]

