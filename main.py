# from fastapi import FastAPI
from dataclasses import dataclass
from litestar import Litestar, get

# app = FastAPI(title="webpy-fastapi", version="1.0.0")

@dataclass
class HelloResponse:
    message: str = "Hello, world!"

@get("/")
async def hello() -> HelloResponse:
    return HelloResponse()

app = Litestar(route_handlers=[hello])