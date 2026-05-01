from fastapi import FastAPI
import models
import database
from routers import todos
from fastapi.middleware.cors import CORSMiddleware  # <-- import CORS

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

# Create FastAPI app
app = FastAPI(title="To-DoList API")

# --- CORS setup ---
origins = [
    "http://localhost:5173",  # your frontend URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],     # allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],     # allow all headers
)

# Include your routes
app.include_router(todos.router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "To-Do API is running 🚀"}
