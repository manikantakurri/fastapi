from fastapi import FastAPI
from typing import Optional
from app.database import Base,engine

from app.routers import task
Base.metadata.create_all(bind=engine) # create table in database

app = FastAPI(title="Task Management API",description="This is a simple task management API built with FastAPI")

app.include_router(task.router)

@app.get("/")
def home():
    return {
        "message":"Welcome to FastAPI"
    }