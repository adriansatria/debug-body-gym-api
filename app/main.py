from fastapi import APIRouter, FastAPI

from app.routers import member, membership_plan
from app.exceptions import exceptionHandler 

app = FastAPI(title="API Body Gym")
exceptionHandler(app)

api = APIRouter(prefix='/api')
api.include_router(member.router)
api.include_router(membership_plan.router)


app.include_router(api)


@app.get("/")
def beranda():
    return {"message": "API berjalan. Buka /docs untuk mencoba."}