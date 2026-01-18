import uuid, time, logging
from observability.context import set_correlation_id, clear_correlation_id

logger = logging.getLogger("app")

class DjangoRequestResponseLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        cid = request.headers.get("X-Correlation-ID") or str(uuid.uuid4())
        set_correlation_id(cid)
        request.correlation_id = cid

        start = time.time()
        try:
            request_body = request.body.decode("utf-8") if request.body else None
        except Exception:
            request_body = None

        response = None
        exc = None
        try:
            response = self.get_response(request)
            return response
        except Exception as e:
            exc = e
            raise
        finally:
            duration_ms = (time.time() - start) * 1000
            try:
                response_body = response.content.decode("utf-8") if response and response.content else None
            except Exception:
                response_body = None

            status_code = response.status_code if response else 500
            logger.info(
                "HTTP request completed",
                extra={
                    "event": "http",
                    "correlation_id": cid,
                    "method": request.method,
                    "path": request.build_absolute_uri(),
                    "status_code": status_code,
                    "duration_ms": round(duration_ms, 2),
                    "request_body": request_body,
                    "response": response_body,
                    "error": str(exc) if exc else None,
                },
            )

            if response:
                response["X-Correlation-ID"] = cid

            clear_correlation_id()

