from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from starlette.exceptions import HTTPException

PESAN_DATABASE = {
    "23505": "Data sudah ada, nilainya tidak boleh sama",
    "23503": "Data terkait tidak ditemukan, atau data ini masih dipakai tabel lain",
    "23502": "Ada kolom wajib yang kosong",
    "23514": "Nilai tidak memenuhi aturan di database",
}


def exceptionHandler(app: FastAPI) -> None:
    @app.exception_handler(HTTPException)
    def error_http(request: Request, exc: HTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"message": exc.detail, "data": None},
            headers=exc.headers,
        )

    @app.exception_handler(RequestValidationError)
    def error_validasi(request: Request, exc: RequestValidationError):
        errors = [
            {"kolom": ".".join(str(x) for x in e["loc"][1:]), "pesan": e["msg"]}
            for e in exc.errors()
        ]
        return JSONResponse(
            status_code=422,
            content={"message": "Data tidak valid", "data": None, "errors": errors},
        )

    @app.exception_handler(IntegrityError)
    def error_database(request: Request, exc: IntegrityError):
        kode = getattr(exc.orig, "sqlstate", None)
        pesan = PESAN_DATABASE.get(kode, "Data melanggar aturan database")
        return JSONResponse(status_code=409, content={"message": pesan, "data": None})