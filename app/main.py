from fastapi import FastAPI
from app.api.router import api_router
from app.database.base import Base
from app.database.session import engine

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="POS System API")

app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "POS API is running"}