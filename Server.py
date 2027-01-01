from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
import os
import uuid
app = FastAPI(title="Make.com Youtube automation")
@app.post("/api")
@app.get("/api")
async def get_api():
     return {"status": "ok"}
async def handle_webhook(payload: dict): 
     return {"status": "ok"}
