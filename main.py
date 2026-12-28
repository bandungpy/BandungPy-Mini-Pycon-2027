from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from api import router as api_router
from pages.counter import router as counter_router
from pages.index import router as index_router
from pages.todo import router as todo_router

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(index_router)
app.include_router(counter_router)
app.include_router(todo_router)
app.include_router(api_router)
