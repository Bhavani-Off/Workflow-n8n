from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.ticket_router import router as ticket_router

app = FastAPI(
    title="AI Customer Support Automation",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174","http://localhost:5173","http://localhost:5175" ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(ticket_router)


@app.get("/")
def home():
    return {
        "message": "AI Customer Support API is running"
    }

