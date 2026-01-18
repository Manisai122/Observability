import time, uuid, logging, requests
from observability.context import get_correlation_id, set_correlation_id

logger = logging.getLogger("app")

class DummyResponse:
    def __init__(self, error_msg):
        self.status_code = 500
        self.text = error_msg
        self.content = error_msg.encode()
        self.ok = False

def call_third_party(url, method="GET", headers=None, data=None, json=None, timeout=10):
    cid = get_correlation_id() or str(uuid.uuid4())
    set_correlation_id(cid)

    headers = dict(headers or {})
    headers.setdefault("User-Agent", "Mozilla/5.0")
    headers.setdefault("Accept", "application/json")
    headers.setdefault("Accept-Encoding", "gzip, deflate")
    headers["X-Correlation-ID"] = cid

    start = time.time()
    resp = None
    exc = None

    try:
        resp = requests.request(method=method, url=url, headers=headers, data=data, json=json, timeout=timeout)
        return resp
    except Exception as e:
        exc = e
        return DummyResponse(str(e))
    finally:
        duration_ms = (time.time() - start) * 1000
        status_code = resp.status_code if resp else 500
        body = None
        try:
            body = resp.text[:2000] if resp else None
        except Exception:
            pass

        logger.info(
            "Third-party API call completed",
            extra={
                "event": "third_party",
                "correlation_id": cid,
                "method": method,
                "path": url,
                "status_code": status_code,
                "duration_ms": round(duration_ms, 2),
                "request_body": json if json is not None else data,
                "response": body,
                "error": str(exc) if exc else None,
            },
        )


