import re
from datetime import datetime
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Response
from pydantic import BaseModel


app = FastAPI(title="Task 5.5 - Common Header Model")

ACCEPT_LANGUAGE_RE = re.compile(r"^[a-z]{2}(?:-[A-Z]{2})?(?:,\s*[a-z]{2}(?:-[A-Z]{2})?(?:;q=(?:0(?:\.\d+)?|1(?:\.0+)?))?)*$")


class CommonHeaders(BaseModel):
    user_agent: str
    accept_language: str


def get_common_headers(
    user_agent: Annotated[str | None, Header(alias="User-Agent")] = None,
    accept_language: Annotated[str | None, Header(alias="Accept-Language")] = None,
) -> CommonHeaders:
    if not user_agent or not accept_language:
        raise HTTPException(status_code=400, detail="Required headers are missing")
    if not ACCEPT_LANGUAGE_RE.match(accept_language):
        raise HTTPException(status_code=400, detail="Invalid Accept-Language format")
    return CommonHeaders(user_agent=user_agent, accept_language=accept_language)


@app.get("/headers")
def headers(common: CommonHeaders = Depends(get_common_headers)):
    return {
        "User-Agent": common.user_agent,
        "Accept-Language": common.accept_language,
    }


@app.get("/info")
def info(response: Response, common: CommonHeaders = Depends(get_common_headers)):
    response.headers["X-Server-Time"] = datetime.now().isoformat(timespec="seconds")
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": common.user_agent,
            "Accept-Language": common.accept_language,
        },
    }
