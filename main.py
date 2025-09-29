from fastapi import FastAPI
from api.routes import router

app=FastAPI(title="FastAPI OpenAI App")

app.include_router(router)

@app.get("/")
def root():
    return {"message":"FastAPI OpenAI app is running !"}