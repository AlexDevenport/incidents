from fastapi import FastAPI
from app.endpoints.v1.incident import router as router_incidents


app = FastAPI()

app.include_router(router_incidents)