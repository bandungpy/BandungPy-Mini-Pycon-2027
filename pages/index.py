from fastapi import APIRouter, Request, Response

from core.jinja_template import templates

router = APIRouter()


@router.get("/")
async def index_page(request: Request) -> Response:
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "contacts": [
                {
                    "label": "Instagram",
                    "value": "@bandungpy",
                    "href": "https://instagram.com/bandungpy",
                },
                {
                    "label": "Twitter / X",
                    "value": "@bandungpy",
                    "href": "https://twitter.com/bandungpy",
                },
                {
                    "label": "Facebook",
                    "value": "fb.me/bandungpy",
                    "href": "https://fb.me/bandungpy",
                },
                {
                    "label": "Telegram",
                    "value": "t.me/bandungpy",
                    "href": "https://t.me/bandungpy",
                },
                {
                    "label": "Email",
                    "value": "bandungpy@gmail.com",
                    "href": "mailto:bandungpy@gmail.com",
                },
                {
                    "label": "PythonID",
                    "value": "halo@python.or.id",
                    "href": "mailto:halo@python.or.id",
                },
            ],
            "telegram_admins": [
                {"label": "@BimaAdi419", "href": "https://t.me/BimaAdi419"},
                {"label": "@Ariahadid", "href": "https://t.me/Ariahadid"},
            ],
        },
    )
