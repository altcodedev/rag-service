import uvicorn
from fastapi import FastAPI
from app.config import PORT
from app.routes import ingest, search

app = FastAPI(title="RAG Service")

app.include_router(ingest.router)
app.include_router(search.router)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=PORT, reload=True)
