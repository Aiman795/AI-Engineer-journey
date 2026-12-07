from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging
import time
from fastapi.middleware.cors import CORSMiddleware
from error import BookNotFoundError
from routers.books import router as books_router

app = FastAPI()

app.include_router(books_router)

origins=[
    "http://127.0.0.1:3000"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    # allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],
)

def write_notification(book_title: str, message=""):
    with open("log.txt", mode="a") as book_file:
        content = f"notification for {book_title}: {message}"
        book_file.write(content)

def error_body(code: str, message: str, details: list | None = None):
    return {"code": code, "message": message, "details": details or []}


@app.exception_handler(BookNotFoundError)
async def book_not_found_handler(request: Request, exc: BookNotFoundError):
    return JSONResponse(
        status_code=404,
        content=error_body("book_not_found", f"Book {exc.book_id} not found"),
    )


@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    details = []
    for error in exc.errors():
        loc = error["loc"]
        details.append(
            {
                "where": loc[0],
                "field": ".".join(str(part) for part in loc[1:]),
                "reason": error["msg"],
            }
        )
    return JSONResponse(
        status_code=422,
        content=error_body("validation_error", "The request data is not valid", details),
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=error_body("http_error", str(exc.detail)),
    )

logging.basicConfig(filename="app.log",level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")

@app.middleware("http")
async def fun_middleware(request:Request,next_call):
    start_time=time.perf_counter()
    response=await next_call(request)
    total_time=time.perf_counter()-start_time
    logging.info(f"method:{request.method},total time:{total_time},path:{request.url.path},status code:{response.status_code}")
    response.headers["X-Process-Time"] = str(total_time)
    return response
