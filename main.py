from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from api import router as api_router
from pages.code_of_conduct import router as code_of_conduct_router
from pages.index import router as index_router


class NoCacheStaticFiles(StaticFiles):
    async def get_response(self, path: str, scope):
        response = await super().get_response(path, scope)
        response.headers["Cache-Control"] = (
            "no-store, no-cache, must-revalidate, max-age=0"
        )
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
        return response


app = FastAPI()

app.mount("/static", NoCacheStaticFiles(directory="static"), name="static")
app.include_router(index_router)
app.include_router(code_of_conduct_router)
app.include_router(api_router)
