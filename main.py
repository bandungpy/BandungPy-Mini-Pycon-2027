from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from api import router as api_router
from pages.code_of_conduct import router as code_of_conduct_router
from pages.index import router as index_router

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(index_router)
app.include_router(code_of_conduct_router)
app.include_router(api_router)
