from fastapi import FastAPI, Header, HTTPException, Request
import httpx
import os
import requests

app = FastAPI(title="Embeddings Proxy Intermediario")

API_KEY = os.environ.get("API_KEY", "changeme")
BASE_URL = "http://embeddings:80"

def get_api_key(request: Request):
    key = request.headers.get("x-api-key")

    if not key:
        auth = request.headers.get("authorization")
        if auth and auth.startswith("Bearer "):
            key = auth.split(" ")[1]

    return key

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_all(request: Request, path: str):
    api_key = get_api_key(request)

    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="No autorizado")
    
    url = f"{BASE_URL}/{path}"

    async with httpx.AsyncClient() as client:
        response = await client.request(
            request.method,
            url,
            headers={k: v for k, v in request.headers.items() if k.lower() not in ["x-api-key", "authorization"]},
            content=await request.body()
        )

    return response.json()
