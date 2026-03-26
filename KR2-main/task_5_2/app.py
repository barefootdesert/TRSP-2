from uuid import uuid4

from fastapi import Cookie, FastAPI, Response
from itsdangerous import BadSignature, Signer
from pydantic import BaseModel


app = FastAPI(title="Task 5.2 - Signed Cookie")

SECRET_KEY = "replace-with-env-secret-in-real-project"
signer = Signer(SECRET_KEY)
valid_credentials = {"user123": "password123"}


class LoginPayload(BaseModel):
    username: str
    password: str


@app.post("/login")
def login(payload: LoginPayload, response: Response):
    if valid_credentials.get(payload.username) != payload.password:
        response.status_code = 401
        return {"message": "Unauthorized"}

    user_id = str(uuid4())
    signature = signer.get_signature(user_id.encode()).decode()
    session_token = f"{user_id}.{signature}"
    response.set_cookie("session_token", session_token, httponly=True, max_age=3600)
    return {"message": "Login successful", "user_id": user_id}


@app.get("/profile")
def profile(session_token: str | None = Cookie(default=None)):
    if not session_token:
        return Response(
            content='{"message":"Unauthorized"}',
            media_type="application/json",
            status_code=401,
        )
    parts = session_token.split(".", maxsplit=1)
    if len(parts) != 2:
        return Response(
            content='{"message":"Unauthorized"}',
            media_type="application/json",
            status_code=401,
        )

    user_id, token_signature = parts
    expected_signature = signer.get_signature(user_id.encode()).decode()
    if token_signature != expected_signature:
        return Response(
            content='{"message":"Unauthorized"}',
            media_type="application/json",
            status_code=401,
        )

    try:
        signer.unsign(user_id.encode() + b"." + token_signature.encode())
    except BadSignature:
        return Response(
            content='{"message":"Unauthorized"}',
            media_type="application/json",
            status_code=401,
        )
    return {"user_id": user_id}
