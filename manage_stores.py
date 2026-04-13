"""
Local CLI for managing stores.
Usage:
    python manage_stores.py create <store_id>
    python manage_stores.py delete <store_id>
    python manage_stores.py list
"""

import json
import secrets
import sys
from pathlib import Path

STORES_FILE = Path("stores.json")


def load():
    return json.loads(STORES_FILE.read_text())


def save(stores):
    STORES_FILE.write_text(json.dumps(stores, indent=2))


def create(store_id: str):
    stores = load()
    if store_id in stores:
        print(f"Store '{store_id}' already exists.")
        return
    api_key = secrets.token_hex(32)
    stores[store_id] = {"api_key": api_key}
    save(stores)
    print(f"Store created: {store_id}")
    print(f"API key: {api_key}")


def delete(store_id: str):
    stores = load()
    if store_id not in stores:
        print(f"Store '{store_id}' not found.")
        return
    del stores[store_id]
    save(stores)
    print(f"Store '{store_id}' deleted.")


def list_stores():
    stores = load()
    if not stores:
        print("No stores found.")
        return
    for store_id, data in stores.items():
        print(f"{store_id}  →  {data['api_key']}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
    elif args[0] == "create" and len(args) == 2:
        create(args[1])
    elif args[0] == "delete" and len(args) == 2:
        delete(args[1])
    elif args[0] == "list":
        list_stores()
    else:
        print(__doc__)
