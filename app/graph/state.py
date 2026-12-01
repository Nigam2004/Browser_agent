from typing import TypedDict,Any


class BrowserAgentState(TypedDict, total=False):
    thread_id: str
    document_thread_id: str
    worker_profile: dict[str, Any]
    login_url: str
    captcha_found: bool
    captcha_image_url: str
    login_success: bool
    login_error: str
    retry_count: int
    add_worker_opened: bool
    first_field: dict
    portal_status: str
