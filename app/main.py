from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .algorithms import second_algorithm

app = FastAPI()

# Enable CORS - to access resources from diff ips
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
    """
    Generates sequence of numbers using second algorithm
    Args:
        n (int): The number of terms.
    Returns:
        JSON response like below:
        {
            "n": 5,
            "result": [0, 1, 1, 2, 3]
        }
    """
    result = second_algorithm(n)
    return {"n": n, "result": result}