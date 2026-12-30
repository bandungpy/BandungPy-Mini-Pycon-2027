import hashlib
from pathlib import Path
from typing import Any, cast

from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from starlette.responses import Response

templates = Jinja2Templates(directory="templates")

_STATIC_DIR = Path("static")


def static_url(path: str) -> str:
    file_path = _STATIC_DIR / path
    try:
        version = hashlib.md5(file_path.read_bytes()).hexdigest()[:8]
    except FileNotFoundError:
        version = "missing"
    return f"/static/{path}?v={version}"


cast(dict[str, Any], templates.env.globals)["static_url"] = static_url


def not_found_response(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "not_found.html",
        {},
        status_code=404,
    )
