import chromadb
from openai import OpenAI
from app.config import OPEN_AI_API_KEY
from app.schemas import Product

chroma = chromadb.PersistentClient(path="chroma_db")
openai = OpenAI(api_key=OPEN_AI_API_KEY)


def _get_collection(store_id: str):
    return chroma.get_or_create_collection(f"store_{store_id}")


def _product_to_text(product: Product) -> str:
    """Converts a product into a plain text chunk that will be embedded."""
    lines = [
        f"Product: {product.name}",
        f"Description: {product.description}",
    ]
    for key, value in product.metadata.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


def _embed(texts: list[str]) -> list[list[float]]:
    """Sends texts to OpenAI and returns their embeddings."""
    response = openai.embeddings.create(
        model="text-embedding-3-small",
        input=texts,
    )
    return [item.embedding for item in response.data]


def upsert_products(store_id: str, products: list[Product]):
    """
    Embeds and stores products in the store's collection.
    Uses upsert so existing products are updated, not duplicated.
    """
    collection = _get_collection(store_id)
    texts = [_product_to_text(p) for p in products]
    embeddings = _embed(texts)

    collection.upsert(
        ids=[p.id for p in products],
        documents=texts,
        embeddings=embeddings,
        metadatas=[{"name": p.name} for p in products],
    )


def clear_store(store_id: str):
    """Wipes all products for a store. Used for full_sync."""
    chroma.delete_collection(f"store_{store_id}")


def search(store_id: str, query: str, k: int = 4) -> list[dict]:
    """
    Embeds the query and returns the k most similar products.
    Each result contains the full product text and its name.
    """
    collection = _get_collection(store_id)
    query_embedding = _embed([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        include=["documents", "metadatas"],
    )

    return [
        {"text": doc, "name": meta["name"]}
        for doc, meta in zip(results["documents"][0], results["metadatas"][0])
    ]
