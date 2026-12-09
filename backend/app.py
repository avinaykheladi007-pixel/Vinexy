import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import torch

app = FastAPI(title="VINEXY GPU Backend")
app.add_middleware(CORSMiddleware, allow_origins=["https://avinaykheladi007-pixel.github.io"], allow_methods=["GET","POST"], allow_headers=["*"])

@app.get("/health")
def health():
    gpu = torch.cuda.is_available()
    return {"ready": False, "gpu_available": gpu, "gpu_name": torch.cuda.get_device_name(0) if gpu else None, "model_loaded": False, "message": "VACE inference adapter not installed"}

@app.post("/transform")
async def transform(video: UploadFile = File(...), style: str = Form(...)):
    await video.close()
    raise HTTPException(503, "AI inference adapter is not installed")
