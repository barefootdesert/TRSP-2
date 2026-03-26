import re

from fastapi import FastAPI, Header, HTTPException


app = FastAPI(title="Task 5.4 - Request Headers")

ACCEPT_LANGUAGE_RE = re.compile(r"^[a-z]{2}(?:-[A-Z]{2})?(?:,\s*[a-z]{2}(?:-[A-Z]{2})?(?:;q=(?:0(?:\.\d+)?|1(?:\.0+)?))?)*$")


@app.get("/headers")
def read_headers(
    user_agent: str | None = Header(default=None, alias="User-Agent"),
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
):
    if not user_agent or not accept_language:
        raise HTTPException(status_code=400, detail="Required headers are missing")

    if not ACCEPT_LANGUAGE_RE.match(accept_language):
        raise HTTPException(status_code=400, detail="Invalid Accept-Language format")

    return {
        "User-Agent": user_agent,
        "Accept-Language": accept_language,
    }
