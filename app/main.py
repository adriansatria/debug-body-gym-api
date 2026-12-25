from fastapi import APIRouter, FastAPI

from app.routers import member
from app.exceptions import exceptionHandler 

app = FastAPI(title="API Body Gym")
exceptionHandler(app)

api = APIRouter(prefix='/api')
api.include_router(member.router)


app.include_router(api)


@app.get("/")
def beranda():
    return {"message": "API berjalan. Buka /docs untuk mencoba."}