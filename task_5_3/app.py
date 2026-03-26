import time
from uuid import uuid4

from fastapi import Cookie, FastAPI, Response
from itsdangerous import BadSignature, Signer
from pydantic import BaseModel


app = FastAPI(title="Task 5.3 - Sliding Session Cookie")

SECRET_KEY = "replace-with-env-secret-in-real-project"
signer = Signer(SECRET_KEY)
valid_credentials = {"user123": "password123"}

SESSION_TTL_SECONDS = 300
SESSION_REFRESH_AFTER_SECONDS = 180


class LoginPayload(BaseModel):
    username: str
    password: str


def build_token(user_id: str, last_activity_ts: int) -> str:
    payload = f"{user_id}.{last_activity_ts}"
    signature = signer.get_signature(payload.encode()).decode()
    return f"{payload}.{signature}"


def parse_and_verify_token(token: str) -> tuple[str, int] | None:
    parts = token.split(".", maxsplit=2)
    if len(parts) != 3:
        return None
    user_id, ts_raw, provided_signature = parts
    payload = f"{user_id}.{ts_raw}"
    expected_signature = signer.get_signature(payload.encode()).decode()
    if provided_signature != expected_signature:
        return None
    try:
        signer.unsign(payload.encode() + b"." + provided_signature.encode())
        last_activity_ts = int(ts_raw)
    except (BadSignature, ValueError):
        return None
    return user_id, last_activity_ts


@app.post("/login")
def login(payload: LoginPayload, response: Response):
    if valid_credentials.get(payload.username) != payload.password:
        response.status_code = 401
        return {"message": "Session expired"}

    user_id = str(uuid4())
    now = int(time.time())
    token = build_token(user_id, now)
    response.set_cookie(
        key="session_token",
        value=token,
        httponly=True,
        secure=False,
        max_age=SESSION_TTL_SECONDS,
    )
    return {"message": "Login successful", "user_id": user_id}


@app.get("/profile")
def profile(response: Response, session_token: str | None = Cookie(default=None)):
    if not session_token:
        response.status_code = 401
        return {"message": "Session expired"}

    parsed = parse_and_verify_token(session_token)
    if parsed is None:
        response.status_code = 401
        return {"message": "Invalid session"}

    user_id, last_activity_ts = parsed
    now = int(time.time())
    diff = now - last_activity_ts

    if diff > SESSION_TTL_SECONDS:
        response.status_code = 401
        return {"message": "Session expired"}

    if SESSION_REFRESH_AFTER_SECONDS <= diff < SESSION_TTL_SECONDS:
        refreshed_token = build_token(user_id, now)
        response.set_cookie(
            key="session_token",
            value=refreshed_token,
            httponly=True,
            secure=False,
            max_age=SESSION_TTL_SECONDS,
        )

    return {"user_id": user_id, "message": "Session is active"}
