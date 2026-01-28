"""
Demo Robot App - Simple app for Remake Platform demo
"""
from fastapi import FastAPI
import os

app = FastAPI(title="Demo Robot App")

@app.get("/")
def home():
    return {"message": "Hello from Demo Robot App!", "status": "running"}

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
