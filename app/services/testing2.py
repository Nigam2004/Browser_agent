
import asyncio
import os
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv
from playwright.async_api import async_playwright

from app.services.date_picker import select_date_picker


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

MANTRA_URL = os.getenv("MANTRA_URL")
MANTRA_USERNAME = os.getenv("MANTRA_USERNAME")
MANTRA_PASSWORD = os.getenv("MANTRA_PASSWORD")
AADHAAR_NUMBER = os.getenv("TEST_AADHAAR_NUMBER")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_safe_url(url: str) -> str:
    """Remove query parameters from URL before logging."""
    parsed = urlparse(url)
    return f"{parsed.netloc}{parsed.path}"


def register_browser_listeners(page):
    """Register browser and network debugging listeners."""

    page.on(
        "request",
        lambda request: print(
            "REQUEST:",
            request.method,
            get_safe_url(request.url)
        )
    )

    page.on(
        "response",
        lambda response: print(
            "RESPONSE:",
            response.status,
            get_safe_url(response.url)
        )
    )

    page.on(
        "requestfailed",
        lambda request: print(
            "REQUEST FAILED:",
            get_safe_url(request.url),
            request.failure
        )
    )

    page.on(
        "pageerror",
        lambda error: print("JAVASCRIPT ERROR:", error)
    )


async def inspect_aadhaar_response(response):
    # print("response:",response)
    """Inspect Aadhaar lookup response without printing personal data."""

    if "GetResignedEmployeeByAadhar" not in response.url:
        return

    print("\n========== AADHAAR LOOKUP ==========")
    print("Status:", response.status)

    try:
        content_type = response.headers.get("content-type", "")
        print("Content-Type:", content_type)

        if "json" not in content_type.lower():
            print("Response is not JSON.")
            return

        data = await response.json()

        print("Response type:", type(data).__name__)

        if isinstance(data, dict):
            print("Response keys:", list(data.keys()))

        elif isinstance(data, list):
            print("Number of records:", len(data))

            if data and isinstance(data[0], dict):
                print("First record keys:", list(data[0].keys()))

        else:
            print("Response value type:", type(data).__name__)

    except Exception as error:
        print("Response inspection error:", str(error))

    print("====================================")


async def handle_dialog(dialog):
    print("dialog:",dialog)
    """Handle JavaScript alert/confirm dialogs."""

    print("JAVASCRIPT DIALOG DETECTED:", dialog.type)

    if dialog.type in ("alert", "confirm"):
        await dialog.accept()
    else:
        await dialog.dismiss()
    return {"dialog":dialog,"status":(True if dialog.type else False)}


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

async def login_to_mantra(page):

    await page.goto(
        MANTRA_URL,
        wait_until="domcontentloaded",
        timeout=60000
    )

    print("Mantra portal opened")
    print("Page title:", await page.title())

    username_field = page.locator(
        'input[type="email"], input[type="text"]'
    ).first

    password_field = page.locator(
        'input[type="password"]'
    ).first

    if await username_field.count() == 0:
        raise Exception("Username field not found")

    if await password_field.count() == 0:
        raise Exception("Password field not found")

    await username_field.fill("md@technomachinetools.in")
    await password_field.fill("Technotools@202")

    print("Login details entered")

    captcha_image = page.locator("#imgcaptcha")

    if await captcha_image.count() > 0:
        print("CAPTCHA image detected")

        Path("uploads").mkdir(exist_ok=True)

        await captcha_image.screenshot(
            path="uploads/captcha.png"
        )

    else:
        print("CAPTCHA image not found")

    # Allow time for manual CAPTCHA entry
    await page.get_by_role(
        "textbox",
        name="Captcha"
    ).click()

    await page.wait_for_timeout(10000)

    await page.get_by_role(
        "button",
        name="Log in"
    ).click()

    await page.wait_for_timeout(10000)

    print("Login completed")


# --------------------------------------------------
# OPEN ADD WORKER PAGE
# --------------------------------------------------

async def open_add_worker_page(page):

    await page.goto(
        "https://mwoc.jindalsteel.com/Master/EmployeeKiosk",
        wait_until="domcontentloaded",
        timeout=60000
    )

    print("Employee Kiosk page opened")

    await page.get_by_role(
        "button",
        name=" Add"
    ).click()

    await page.wait_for_timeout(3000)

    print("Add Worker form opened")


# --------------------------------------------------
# AADHAAR LOOKUP
# --------------------------------------------------

async def enter_aadhaar_number(page):

    if not AADHAAR_NUMBER:
        raise ValueError(
            "TEST_AADHAAR_NUMBER missing in .env"
        )

    aadhaar_input = page.locator("#AadharCard")

    await aadhaar_input.wait_for(state="visible")

    await aadhaar_input.fill("")

    await aadhaar_input.press_sequentially(
        "388780287998",
        delay=150
    )

    print("Aadhaar number entered")

    await aadhaar_input.press("Tab")

    print("Waiting for Aadhaar lookup...")

    await page.wait_for_timeout(15000)

    print("Aadhaar lookup wait completed")


# --------------------------------------------------
# MAIN BROWSER FUNCTION
# --------------------------------------------------

async def open_mantra_portal():

    if not all([
        MANTRA_URL,
        MANTRA_USERNAME,
        MANTRA_PASSWORD
    ]):
        raise ValueError(
            "Mantra URL or credentials missing in .env"
        )

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=False,
            channel="chrome",
            slow_mo=300
        )

        page = await browser.new_page()

        # Register listeners before portal interactions
        # register_browser_listeners(page)

        # page.on("response", inspect_aadhaar_response)
        page.on("dialog", handle_dialog)

        try:

            # 1. Login
            await login_to_mantra(page)

            # 2. Open Add Worker
            await open_add_worker_page(page)

            # 3. Aadhaar lookup
            await enter_aadhaar_number(page)

            # 4. Continue with your other form fields here
            # Example:
            #
            # await page.locator("#FirstName").fill("...")
            # await select_date_picker(page, "...", "#DOB")

            print("Current URL:", page.url)
            print("Page title:", await page.title())

            # Keep browser open for manual inspection
            await page.pause()

        except Exception as exc:

            print("Portal automation error:", str(exc))

            raise

        finally:

            await browser.close()


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    asyncio.run(open_mantra_portal())
