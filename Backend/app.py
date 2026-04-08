from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="AI Deal Intelligence API")

app.include_router(router)