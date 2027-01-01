from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
import os
import uuid
​app = FastAPI(title="Make.com to YouTube Automation")
​@app.post("/api")
async def handle_webhook(payload: dict):
return {"status": "ok"}
