from fastapi import FastAPI
from route_service import get_routes

app = FastAPI()

@app.get("/routes")

def routes(origin: str, destination: str):

    routes = get_routes(origin, destination)

    return {
        "routes": routes
    }