from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from api.router import api_router   # Custom File Router Path
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="URL Shortener")

app.include_router(api_router)

origins = [
    "http://localhost:3000",
    "https://gtamodi.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )