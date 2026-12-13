from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="SmartBiz AI API", version="1.0.0", description="Starter API for SmartBiz AI")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class HealthResponse(BaseModel):
    ok: bool
    app: str
    status: str

@app.get("/", response_model=HealthResponse)
def health():
    return HealthResponse(ok=True, app="SmartBiz AI API", status="starter")

@app.get("/api/v1/modules")
def modules():
    return {"modules": ["overview", "sales", "inventory", "customers", "finance", "reports", "ai", "automation"], "note": "Starter API; connect authentication and persistent storage before production."}
