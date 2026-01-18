import uuid, time, logging
from starlette.middleware.base import BaseHTTPMiddleware
from observability.context import set_correlation_id, clear_correlation_id

logger = logging.getLogger("app")

class FastAPIRequestResponseLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        cid = request.headers.get("X-Correlation-ID") or str(uuid.uuid4())
        set_correlation_id(cid)

        start = time.time()

        # request body
        try:
            body_bytes = await request.body()
            request_body = body_bytes.decode("utf-8") if body_bytes else None
        except Exception:
            request_body = None

        response = None
        exc = None
        try:
            response = await call_next(request)
            return response
        except Exception as e:
            exc = e
            raise
        finally:
            duration_ms = (time.time() - start) * 1000
            status_code = getattr(response, "status_code", 500)

            logger.info(
                "HTTP request completed",
                extra={
                    "event": "http",
                    "correlation_id": cid,
                    "method": request.method,
                    "path": str(request.url),
                    "status_code": status_code,
                    "duration_ms": round(duration_ms, 2),
                    "request_body": request_body,
                    "response": None,  # don’t force-read response body in ASGI
                    "error": str(exc) if exc else None,
                },
            )

            if response:
                response.headers["X-Correlation-ID"] = cid

            clear_correlation_id()

