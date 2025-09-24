from fastapi import FastAPI
from .routers import products
from .middleware import APIKeyMiddleware

app = FastAPI(title="Stantech Assignment - Product CRUD")

# add API key middleware (reads SECRET_API_KEY env var)
app.add_middleware(APIKeyMiddleware)

app.include_router(products.router)

@app.get("/health")
def health():
    return {"status": "ok"}
