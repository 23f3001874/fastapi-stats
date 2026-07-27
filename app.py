"""Entry point. Mounts the mailroom action gate & incident agent router.

Run locally:  uvicorn app:app --host 0.0.0.0 --port 8000
"""
import os

from fastapi import FastAPI, Request

import mailroom
import incident_agent

app = FastAPI(title="GA5 Multi-Solver Agent")
app.include_router(mailroom.router)
app.include_router(incident_agent.router)

ALIASES = ["/mailroom", "/q9", "/gate", "/action-gate"]


async def alias(request: Request):
    return await mailroom.mailroom(request)


for _path in ALIASES:
    app.post(_path)(alias)


@app.get("/")
async def health():
    return {
        "ok": True,
        "service": "ga5-multi-agent-solver",
        "profiles": [mailroom.PROFILE, incident_agent.PROFILE],
        "endpoints": ["/v2/incidents", "/propose", "/commit"]
    }


@app.get("/health")
async def health2():
    return {"ok": True}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
