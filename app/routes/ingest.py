from fastapi import APIRouter, Depends
from app.auth import verify_store_key
from app.schemas import IngestRequest, IngestResponse
from app.services import vectorstore

router = APIRouter()


@router.post("/ingest", response_model=IngestResponse)
def ingest(body: IngestRequest, store_id: str = Depends(verify_store_key)):
    if body.full_sync:
        vectorstore.clear_store(store_id)

    vectorstore.upsert_products(store_id, body.products)

    return IngestResponse(store_id=store_id, ingested=len(body.products))
