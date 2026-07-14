# app/db/mongo.py
# import os
# from pymongo import MongoClient
# from dotenv import load_dotenv

# load_dotenv()

# client = MongoClient(os.getenv("MONGODB_URI"))
# db = client[os.getenv("DB_NAME")]

# corpus_col = db["corpora"]
# doc_col = db["documents"]
# embed_col = db["embeddings"]

import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

if not MONGO_URI:
    raise RuntimeError("❌ MONGO_URI not found in environment")

if "mongodb.net" not in MONGO_URI:
    raise RuntimeError("❌ NOT CONNECTED TO MONGODB ATLAS")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

corpus_col = db["corpora"]
doc_col = db["documents"]
embed_col = db["embeddings"]
chat_col = db["chat_history"]
