from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .algorithms import second_algorithm

app = FastAPI()


app.add_middleware(
    CORSMiddleware, allow_origins=["*"],
    allow_credentials=True, allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/api/second_algo")
def second_algo(n: int):
    result = second_algorithm(n)
    return {"n": n, "result": result}