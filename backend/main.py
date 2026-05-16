from __future__ import annotations

import os
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from walking_time_service import calculate_walking_time, get_gate_metadata


app = FastAPI(title="Changi Gate Walking Calculator API")

DEFAULT_CORS_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]


def get_cors_origins() -> list[str]:
    configured_origins = os.getenv("CORS_ORIGINS")
    if not configured_origins:
        return DEFAULT_CORS_ORIGINS

    return [
        origin.strip()
        for origin in configured_origins.split(",")
        if origin.strip()
    ]


app.add_middleware(
    CORSMiddleware,
    allow_origins=get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CalculateRequest(BaseModel):
    start_gate: str = Field(..., min_length=1)
    end_gate: str = Field(..., min_length=1)


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/gates")
def list_gates() -> dict[str, Any]:
    return get_gate_metadata()


@app.post("/api/calculate")
def calculate_route(payload: CalculateRequest) -> dict[str, Any]:
    try:
        return calculate_walking_time(payload.start_gate, payload.end_gate)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
