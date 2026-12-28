from fastapi import APIRouter, Query, Request, Response

from core.jinja_template import templates

router = APIRouter()


@router.get("/counter")
async def counter_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "counter.html",
        {"value": 0},
    )


@router.post("/counter/increment")
async def counter_increment(
    request: Request,
    count: int = Query(default=0),
) -> Response:
    return templates.TemplateResponse(
        request,
        "partials/counter.html",
        {"value": count + 1},
    )


@router.post("/counter/decrement")
async def counter_decrement(
    request: Request,
    count: int = Query(default=0),
) -> Response:
    return templates.TemplateResponse(
        request,
        "partials/counter.html",
        {"value": count - 1},
    )


@router.post("/counter/reset")
async def counter_reset(
    request: Request,
    count: int = Query(default=0),
) -> Response:
    return templates.TemplateResponse(
        request,
        "partials/counter.html",
        {"value": 0},
    )
