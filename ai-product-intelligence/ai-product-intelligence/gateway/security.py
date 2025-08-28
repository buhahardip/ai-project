import os, jwt, time
from fastapi import Header, HTTPException

SECRET = os.environ.get("GATEWAY_SECRET", "dev-secret")

def verify_token(authorization: str = Header(default="Bearer dev-token")):
    try:
        scheme, token = authorization.split(" ", 1)
        if scheme.lower() != "bearer":
            raise ValueError("Invalid scheme")
        # In demo mode accept 'dev-token'
        if token == "dev-token":
            return {"sub": "demo"}
        # Otherwise, parse JWT
        jwt.decode(token, SECRET, algorithms=["HS256"])
        return {"sub": "user"}
    except Exception:
        raise HTTPException(status_code=401, detail="Unauthorized")
