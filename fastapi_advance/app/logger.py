import logging
from app.middleware import request_id_ctx, user_id_ctx, client_ip_ctx


class RequestContextFilter(logging.Filter):
    # this method runs BEFORE every log line is written
    # it injects contextvars values into the log record automatically
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id_ctx.get("")
        record.client_ip = client_ip_ctx.get("unknown")
        record.user_id = user_id_ctx.get("") or "anonymous"
        # returning True means "yes, emit this log line"
        return True