import os
import sys

# Automatically ensure project root and backend folder are in sys.path
# This allows running via:
# 1. python main.py (from backend/)
# 2. uvicorn main:app (from backend/)
# 3. uvicorn backend.main:app (from project root)
# 4. docker / anywhere else without manual PYTHONPATH configuration
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_ROOT_DIR = os.path.dirname(_BASE_DIR)
for _p in [_ROOT_DIR, _BASE_DIR]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import router
from backend import database
from backend.models import database_models

# Create all database tables
database_models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="SignalFusion API")

# Setup CORS for the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
