import os
from google.cloud import storage
from fastapi import FastAPI
import json
import base64


app = FastAPI()

@app.get("/")
def health_check():
    return {"cloud_function":"gcs_event_processor", "status":"ok"}

@app.post("/")
def process_gcs_event(event):
    
