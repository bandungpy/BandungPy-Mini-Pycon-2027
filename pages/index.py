from fastapi import APIRouter, Request, Response

from core.jinja_template import templates

router = APIRouter()


@router.get("/")
async def index_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "index.html",
        {},
    )
