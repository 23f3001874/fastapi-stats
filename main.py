import time
import uuid
from fastapi import FastAPI, Request, Response, Query
from fastapi.responses import JSONResponse

app = FastAPI()

EMAIL = "23f3001874@ds.study.iitm.ac.in"
ALLOWED_ORIGIN = "https://wilsonsuraiya7.github.io"


@app.middleware("http")
async def add_middleware_headers(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.time()

    # Handle CORS preflight (OPTIONS) manually — strict per-origin policy
    if request.method == "OPTIONS":
        origin = request.headers.get("origin", "")
        if origin == ALLOWED_ORIGIN:
            response = Response(status_code=204)
            response.headers["Access-Control-Allow-Origin"] = ALLOWED_ORIGIN
            response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
            response.headers["Access-Control-Allow-Headers"] = "*"
            response.headers["Access-Control-Max-Age"] = "86400"
        else:
            # Reject preflight from any other origin — no ACAO header
            response = Response(status_code=403)
        process_time = time.time() - start_time
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = f"{process_time:.6f}"
        return response

    response = await call_next(request)

    process_time = time.time() - start_time
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = f"{process_time:.6f}"

    # Add CORS header only for the allowed origin on actual requests
    origin = request.headers.get("origin", "")
    if origin == ALLOWED_ORIGIN:
        response.headers["Access-Control-Allow-Origin"] = ALLOWED_ORIGIN
        response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "*"

    return response


@app.get("/stats")
async def stats(values: str = Query(...)):
    nums = [int(v.strip()) for v in values.split(",") if v.strip()]

    count = len(nums)
    total = sum(nums)
    minimum = min(nums)
    maximum = max(nums)
    mean = total / count if count > 0 else 0.0

    return JSONResponse({
        "email": EMAIL,
        "count": count,
        "sum": total,
        "min": minimum,
        "max": maximum,
        "mean": round(mean, 6),
    })


@app.get("/")
async def root():
    return {"status": "ok", "service": "stats"}
