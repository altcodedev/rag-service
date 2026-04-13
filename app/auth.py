import json
from pathlib import Path
from fastapi import Header, HTTPException

STORES_FILE = Path(__file__).parent.parent / "stores.json"


def load_stores() -> dict:
    return json.loads(STORES_FILE.read_text())


def verify_store_key(authorization: str = Header()) -> str:
    """
    FastAPI dependency that validates the store API key.
    Returns the store_id if valid, raises 401 otherwise.

    Expected header format:  Authorization: Bearer <api_key>
    """
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header format. Expected: Bearer <api_key>")

    api_key = authorization.removeprefix("Bearer ")
    stores = load_stores()

    for store_id, store_data in stores.items():
        if store_data["api_key"] == api_key:
            return store_id

    raise HTTPException(status_code=401, detail="Invalid API key")
