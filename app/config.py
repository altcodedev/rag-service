import os
from dotenv import load_dotenv

load_dotenv()

OPEN_AI_API_KEY = os.environ["OPEN_AI_API_KEY"]
PORT = int(os.environ.get("PORT", 8937))
