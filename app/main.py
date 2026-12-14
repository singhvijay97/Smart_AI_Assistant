from fastapi import FastAPI
from routers.ask import router as ask_router

app=FastAPI()

app.include_router(ask_router)

@app.get("/")
def home():
    return {
        "message":"Welcome to Smart AI Assistant"
    }

@app.get("v1")
def home2():
    return {
         "message":"Welcome to Smart AI Assistant"
    }




