import asyncio
import os
import re
from app.services.date_picker import select_date_picker
from dotenv import load_dotenv
from app.services.testing2 import handle_dialog
from playwright.async_api import async_playwright
from app.services.mantra_partial_field import mantra_partial_selectors
from app.services.mantra_all_field import mantra_all_selectors

load_dotenv()

MANTRA_URL = os.getenv("MANTRA_URL")
MANTRA_USERNAME = os.getenv("MANTRA_USERNAME")
MANTRA_PASSWORD = os.getenv("MANTRA_PASSWORD")
MANTRA_AADHAAR = os.getenv("MANTRA_AADHAAR")


async def open_mantra_portal():

    if not all([MANTRA_URL, MANTRA_USERNAME, MANTRA_PASSWORD]):
        raise ValueError("Mantra credentials or URL missing in .env")

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=False
        )

        page = await browser.new_page()
        page.on("dialog",handle_dialog)
        
       
        try:
            # Open portal
            await page.goto(
                MANTRA_URL,
                wait_until="domcontentloaded",
                timeout=60000
            )

            print("Mantra portal opened")
            print("Page title:", await page.title())

            # Identify login fields
            username_field = page.locator(
                'input[type="email"], input[type="text"]'
            ).first

            password_field = page.locator(
                'input[type="password"]'
            ).first
           
            # Check login fields
            if await username_field.count() == 0:
                print("Username field not found")
                await page.pause()
                return

            if await password_field.count() == 0:
                print("Password field not found")
                await page.pause()
                return

            # Fill login details
            await username_field.fill("md@technomachinetools.in")
            await password_field.fill("Technotools@202")

            print("Login details entered")

            captcha_image = page.locator("#imgcaptcha")
            if await captcha_image.count() > 0:
                print("CAPTCHA image detected")
                await captcha_image.screenshot(
                path="uploads/captcha.png")

            else:
                print("CAPTCHA image not found")
            await page.get_by_role("textbox", name="Captcha").click()
            await page.wait_for_timeout(10000)
            await page.get_by_role("button", name="Log in").click()
            # Allow the portal to respond
            await page.wait_for_timeout(10000)
            print("wait 10sec")
            await page.goto(
                f"{MANTRA_URL.rstrip('/')}/Master/EmployeeKiosk",
                wait_until="domcontentloaded",
                timeout=60000
            )
            await page.get_by_role("button", name=" Add").click()
            await page.wait_for_timeout(3000)
            if not MANTRA_AADHAAR:
                raise ValueError("MANTRA_AADHAAR missing in .env")
            await page.locator("#AadharCard").press_sequentially("388780287998",delay=500)
            await page.wait_for_timeout(1000)
            await page.locator("#AadharCard").press("Tab")
            await page.wait_for_timeout(5000)
            first_name=page.locator("#FirstName")
            value = await first_name.input_value()
            if value.strip():
                print("First Name field is filled:", value)
                await mantra_partial_selectors(page)
            else:
                 print("First Name field is empty")
                 await mantra_all_selectors(page)

            print("Current URL:", page.url)
            print("Page title:", await page.title())
            # Keep browser open for inspection
            await page.pause()

        except Exception as exc:
            print("Portal automation error:", str(exc))

        finally:
            await browser.close()


if __name__ == "__main__":
    asyncio.run(open_mantra_portal())