from typing import TypedDict,Any,Optional


class BrowserAgentState(TypedDict, total=False):
    thread_id: str
    document_thread_id: str
    documents: list[dict]
    worker_profile: dict[str, Any]
    image_path: Optional[str]
    image_uploaded: bool
    documents_uploaded: bool
    login_url: str
    captcha_found: bool
    captcha_image_url: str
    login_success: bool
    login_error: str
    retry_count: int
    add_worker_opened: bool
    first_field: dict
    status: str
