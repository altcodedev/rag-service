from pydantic import BaseModel


class Product(BaseModel):
    id: str
    name: str
    description: str
    metadata: dict[str, str] = {}


class IngestRequest(BaseModel):
    products: list[Product]
    full_sync: bool = False


class IngestResponse(BaseModel):
    store_id: str
    ingested: int


class SearchRequest(BaseModel):
    query: str


class SearchResponse(BaseModel):
    answer: str
    sources: list[str]
