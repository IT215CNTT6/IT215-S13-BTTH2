from typing import Optional, Any
from pydantic import BaseModel
from datetime import datetime, timezone
from fastapi import HTTPException, Request


class APIResponse (BaseModel):
    status_code: int
    message: str
    data: Optional[Any]
    error: Optional[str]
    time_stamp: str
    path: str


def success_response(status_code: int, message: str, data: Any, request: Request):
    return APIResponse (
        status_code= status_code,
        message= message,
        data= data,
        error = None,
        time_stamp= datetime.now(timezone.utc).isoformat(),
        path= request.url.path
    )

def fail_response(status_code: int, message: str, error: str, request: Request):
    raise HTTPException (
        status_code= status_code,
        detail= {
            "status_code": status_code,
            "message": message,
            "data": None,
            "error": error,
            "time_stamp": datetime.now(timezone.utc).isoformat(),
            "path": request.url.path
        }
    )