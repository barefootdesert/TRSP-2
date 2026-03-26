from uuid import uuid4

from fastapi import Cookie, FastAPI, Response
from pydantic import BaseModel


app = FastAPI(title="Task 5.1 - Cookie Auth")

# Demo storage for active sessions: token -> username
active_sessions: dict[str, str] = {}


class LoginPayload(BaseModel):
    username: str
    password: str


@app.post("/login")
def login(payload: LoginPayload, response: Response):
    if not payload.username or not payload.password:
        response.status_code = 401
        return {"message": "Unauthorized"}

    session_token = str(uuid4())
    active_sessions[session_token] = payload.username
    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        max_age=3600,
    )
    return {"message": "Login successful"}


@app.get("/user")
def get_user(session_token: str | None = Cookie(default=None)):
    if not session_token or session_token not in active_sessions:
        return Response(
            content='{"message":"Unauthorized"}',
            media_type="application/json",
            status_code=401,
        )
    return {"username": active_sessions[session_token]}
