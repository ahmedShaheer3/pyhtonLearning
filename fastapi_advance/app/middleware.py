import time
import uuid
import logging
from contextvars import ContextVar

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


# ── context variables — set per-request, readable anywhere ──────────
# declared once at module level (app lifecycle)
# but each request gets its own isolated VALUE (request lifecycle)
request_id_ctx: ContextVar[str] = ContextVar("request_id", default="")
client_ip_ctx: ContextVar[str] = ContextVar("client_ip", default="unknown")
user_id_ctx: ContextVar[str] = ContextVar("user_id", default="anonymous")
# user_id_ctx starts empty — gets filled by get_current_user in dependencies.py
# for public routes (no auth), it stays "" — that's fine, logs just won't have userId

logger = logging.getLogger("app.middleware")


class RequestMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next) -> Response:
        # ── 1. request ID ──
        req_id = request.headers.get("X-Request-Id") or str(uuid.uuid4())
        request_id_ctx.set(req_id)
        request.state.request_id = req_id

        # ── 2. client IP ──
        # X-Forwarded-For is set by proxies/load balancers (ALB, nginx)
        # it contains the real client IP, not the proxy IP
        # format: "client_ip, proxy1_ip, proxy2_ip" — first one is the real client
        forwarded = request.headers.get("X-Forwarded-For")
        if forwarded:
            # take the first IP — that's the original client
            ip = forwarded.split(",")[0].strip()
        else:
            # no proxy — use the direct connection IP
            # request.client can be None in testing
            ip = request.client.host if request.client else "unknown"

        client_ip_ctx.set(ip)
        request.state.client_ip = ip

        # ── 3. log incoming request ──
        logger.info(
            "Request started | %s %s | ip=%s | request_id=%s",
            request.method,
            request.url.path,
            ip,
            req_id,
        )

        # ── 4. measure processing time ──
        start = time.perf_counter()

        # ── 5. call the actual route handler ──
        response = await call_next(request)

        # ── 6. calculate duration ──
        duration = time.perf_counter() - start
        duration_ms = round(duration * 1000, 2)

        # ── 7. log response with userId if available ──
        current_user_id = user_id_ctx.get()
        logger.info(
            "Request finished | %s %s | status=%s | duration=%sms | ip=%s | user_id=%s | request_id=%s",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
            ip,
            current_user_id or "anonymous",
            req_id,
        )

        # ── 8. slow API warning (>3 seconds) ──
        if duration > 3:
            logger.warning(
                "Slow API detected | %s %s | duration=%sms | request_id=%s",
                request.method,
                request.url.path,
                duration_ms,
                req_id,
            )

        # ── 9. response headers ──
        response.headers["X-Request-Id"] = req_id
        response.headers["X-Process-Time"] = str(duration_ms)

        return response