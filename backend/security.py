import os
import secrets

from fastapi import Header, HTTPException


MIN_SECRET_LENGTH = 32


def _configured_secret(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise HTTPException(
            status_code=503,
            detail=f"{name} is not configured",
        )
    if len(value) < MIN_SECRET_LENGTH:
        raise HTTPException(
            status_code=503,
            detail=f"{name} must be at least {MIN_SECRET_LENGTH} characters",
        )
    return value


def token_matches(provided: str | None, expected: str) -> bool:
    return bool(provided) and secrets.compare_digest(
        provided.encode("utf-8"),
        expected.encode("utf-8"),
    )


def _bearer_token(authorization: str | None) -> str | None:
    if not authorization:
        return None
    scheme, separator, token = authorization.partition(" ")
    if not separator or scheme.lower() != "bearer" or not token:
        return None
    return token


def _require_token(authorization: str | None, setting: str) -> None:
    expected = _configured_secret(setting)
    if not token_matches(_bearer_token(authorization), expected):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing bearer token",
            headers={"WWW-Authenticate": "Bearer"},
        )


def require_api_token(
    authorization: str | None = Header(default=None),
) -> None:
    _require_token(authorization, "SIGNALFUSION_API_TOKEN")


def require_wazuh_token(
    authorization: str | None = Header(default=None),
) -> None:
    _require_token(authorization, "WAZUH_WEBHOOK_TOKEN")


def websocket_api_token(websocket_protocols: str | None) -> str | None:
    if not websocket_protocols:
        return None
    for protocol in websocket_protocols.split(","):
        protocol = protocol.strip()
        if protocol.startswith("bearer."):
            return protocol[len("bearer.") :]
    return None


def is_valid_api_token(provided: str | None) -> bool:
    expected = _configured_secret("SIGNALFUSION_API_TOKEN")
    return token_matches(provided, expected)
