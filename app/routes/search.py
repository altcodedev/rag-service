from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from app.auth import verify_store_key
from app.schemas import SearchRequest
from app.services import vectorstore, llm

router = APIRouter()


@router.post("/search")
def search(body: SearchRequest, store_id: str = Depends(verify_store_key)):
    results = vectorstore.search(store_id, body.query)

    return StreamingResponse(
        llm.ask_stream(body.query, results),
        media_type="text/plain",
    )
