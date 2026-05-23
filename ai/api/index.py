import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app  # noqa: E402 — FastAPI ASGI app
from starlette.middleware.base import BaseHTTPMiddleware


class StripApiPrefix(BaseHTTPMiddleware):
    """Vercel routes all traffic to /api/index, but FastAPI routes are /chat, /health, etc.
    This middleware strips the leading /api so the paths match."""
    async def dispatch(self, request, call_next):
        if request.url.path.startswith("/api"):
            # /api       → /
            # /api/chat  → /chat
            request.scope["path"] = request.url.path[4:] or "/"
        return await call_next(request)


app.add_middleware(StripApiPrefix)
