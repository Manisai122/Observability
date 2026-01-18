# observability/__init__.py
from .context import set_correlation_id, get_correlation_id, clear_correlation_id
from .django_middleware import DjangoRequestResponseLoggingMiddleware
from .fastapi_middleware import FastAPIRequestResponseLoggingMiddleware
from .http_client import call_third_party
from .logging_config import configure_json_logging

