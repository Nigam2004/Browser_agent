from uuid import uuid4
from fastapi import APIRouter, HTTPException,UploadFile, File
from pathlib import Path
from langgraph.types import Command
from app.schemas.browser import BrowserStartRequest
from app.graph.workflow import agent
from app.core.database import db
from app.schemas.session import CaptchaSubmission, LoginRetry
from app.core.config import settings
from app.services.browser_sessions import (
    close_all_sessions,
    close_session,
    get_session,
)

router = APIRouter()

def thread_config(thread_id: str) -> dict:
    return {"configurable": {"thread_id": thread_id}}

def format_result(thread_id: str, result: dict) -> dict:
    interrupts = result.get("__interrupt__", ())
    if interrupts:
        return  {
            "thread_id": thread_id,
            "paused":True,
            "interrupts":[item.value for item in interrupts],
            "portal_status": result.get("portal_status", "running")
        }

    return {
        "thread_id": thread_id,
        "worker_profile": result.get("worker_profile"),
        "portal_status": result.get("portal_status", "running"),
        "captcha_found": result.get("captcha_found", False),
        "captcha_image_url": result.get("captcha_image_url"),
        "login_success": result.get("login_success"),
        "login_error": result.get("login_error"),
        "add_worker_opened": result.get("add_worker_opened", False),
        "first_field": result.get("first_field"),
    }

@router.get("/health")
async def health():
    return {"status": "ok", "service": "mantra-browser-agent"}

@router.post("/sessions/start")
async def start_session(request: BrowserStartRequest):
    existing_thread= await db.document_threads.find_one({
        "thread_id": request.document_thread_id
    })
    print("show_values:",type(existing_thread["values"]["mapped_data"]))
    thread_id = str(uuid4())
    initial_state = {
        "thread_id": thread_id,
        "worker_profile":existing_thread["values"]["mapped_data"],
        "document_thread_id": request.document_thread_id,
        "documents":existing_thread["values"]["documents"],
        "retry_count": 0,
        "portal_status": "started"
    }
    try:
        result = await agent.ainvoke(
            initial_state,
            config=thread_config(thread_id),
        )
        return format_result(thread_id, result)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

@router.post("/sessions/captcha_fill/{thread_id}")
async def submit_captcha(thread_id: str, body: CaptchaSubmission):
    try:
        get_session(thread_id)
        result = await agent.ainvoke(
            Command(resume=body.captcha_text),
            config=thread_config(thread_id),
        )
        return format_result(thread_id, result)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.post("/sessions/retry-login/{thread_id}")
async def retry_login(thread_id: str, body: LoginRetry):
    try:
        get_session(thread_id)
        result = await agent.ainvoke(
            Command(resume={"username": body.username, "password": body.password}),
            config=thread_config(thread_id),
        )
        return format_result(thread_id, result)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

@router.post("/sessions/upload-image/{thread_id}")
async def upload_worker_image(
    thread_id: str,
    image: UploadFile = File(...)
):

    if image.content_type not in [
        "image/jpeg",
        "image/png"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Only JPG and PNG images are allowed."
        )

    extension = Path(image.filename or "").suffix.lower()

    if extension not in [".jpg", ".jpeg", ".png"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid image extension."
        )

    image_path = settings.data_dir/ f"{thread_id}{extension}"

    content = await image.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Empty image file."
        )

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Image size must not exceed 5 MB."
        )

    image_path.write_bytes(content)

    # Resume the interrupted LangGraph workflow
    result = await agent.ainvoke(
        Command(
            resume={
                "image_path": str(image_path.resolve())
            }
        ),
        config=thread_config(thread_id)
    )

    return {
        "message": "Image uploaded and workflow resumed.",
        "thread_id": thread_id,
        "image_path": str(image_path.resolve()),
        "workflow_status": result.get("status")
    }


@router.get("/sessions/status/{thread_id}")
async def session_status(thread_id: str):
    try:
        get_session(thread_id)
        snapshot = await agent.aget_state(thread_config(thread_id))
        values = snapshot.values or {}
        return {
            "thread_id": thread_id,
            "next": list(snapshot.next),
            "status": values.get("status"),
            "captcha_found": values.get("captcha_found", False),
            "login_success": values.get("login_success"),
            "add_worker_opened": values.get("add_worker_opened", False),
            "first_field": values.get("first_field")
        }
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.delete("/sessions/{thread_id}")
async def close_browser_session(thread_id: str):
    try:
        get_session(thread_id)
        await close_session(thread_id)
        return {"thread_id": thread_id, "status": "browser_closed"}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
