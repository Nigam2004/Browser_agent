from pydantic import BaseModel
from typing import Any


class BrowserStartRequest(BaseModel):
    document_thread_id: str
    user_id: str


class BrowserStartResponse(BaseModel):
    document_thread_id: str
    browser_thread_id: str
    status: str
    message: str