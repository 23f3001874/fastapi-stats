# FastAPI Stats Service

A FastAPI service that computes descriptive statistics with strict CORS enforcement.

## Endpoint

`GET /stats?values=1,2,3,...`

Returns JSON with `email`, `count`, `sum`, `min`, `max`, `mean`.

## CORS Policy

Only allows requests from `https://wilsonsuraiya7.github.io`.

## Deploy to Render

1. Push this repo to GitHub
2. Create a new Web Service on Render pointing to the repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
