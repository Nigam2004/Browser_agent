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
            await username_field.fill(MANTRA_USERNAME)
            await password_field.fill(MANTRA_PASSWORD)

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
            await page.locator("#AadharCard").press_sequentially("822391475185",delay=500)
            await page.wait_for_timeout(1000)
            await page.locator("#AadharCard").press("Tab")
            await page.wait_for_timeout(5000)
#             await page.locator("#FirstName").press_sequentially(worker_profile["First Name"],delay=150)
#             await page.locator("#MiddleName").press_sequentially(worker_profile["Middle Name"])
#             await page.locator("#LastName").press_sequentially(worker_profile["Last Name"],delay=150)
#             await page.get_by_role("textbox", name="Contact Number*").fill(worker_profile["Contact Number"])
#             ##gender selection
#             await page.locator("#divGender").get_by_role("link", name="Please Select").click()
#             await page.get_by_role("combobox", name="Gender", exact=True).fill(worker_profile["Gender"])
#             await page.get_by_role("combobox", name="Gender", exact=True).press("Enter")
#             #dob date picker
#             await select_date_picker(page, worker_profile["Date Of Birth"],"#DOB")
#             #doj date picker
#             await select_date_picker(page, worker_profile["Date Of Joining"],"#DOJ")
#             #old gate pass fill
#             await page.get_by_role("textbox", name="Old Gate-Pass Id**").fill(worker_profile["Old Gate-Pass Id"])
#             #father name fill
#             await page.get_by_role("textbox", name="Father Name*").fill(worker_profile["Father Name"])
#             #marital status selection
#             await page.locator("#s2id_MaritalStatus").get_by_role("link", name="Please Select").click()
#             await page.get_by_role("combobox", name="Marital Status*").click()
#             await page.get_by_role("combobox", name="Marital Status*").fill(worker_profile["Marital Status"])
#             # worker_profile["Marital Status"]
#             await page.get_by_role("combobox", name="Marital Status*").press("Enter")
#             #princple employer
#             await page.locator("#divCompCode").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen10_search").fill(worker_profile["Princple employer"])
#             await page.locator("#s2id_autogen10_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #pland details
#             await page.locator("#s2id_Plant > .select2-choice").click()
#             await page.get_by_role("combobox", name="PlantPlant*Height Pass").fill(worker_profile["Plant"])
#             await page.get_by_role("combobox", name="PlantPlant*Height Pass").press("Enter")
#             await page.wait_for_timeout(2000)
#             #entity type
#             await page.locator("#divEntityType").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen6_search").fill(worker_profile["Entity Type"])
#             await page.locator("#s2id_autogen6_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #designation
#             await page.locator("#s2id_Designation > .select2-choice").click()
#             await page.get_by_role("combobox", name="Designation", exact=True).fill(worker_profile["Designation"])
#             await page.get_by_role("combobox", name="Designation", exact=True).press("Enter")
#             await page.wait_for_timeout(2000)
#             #shift
#             await page.locator("#s2id_Shift > .select2-choice").click()
#             await page.locator("#s2id_autogen14_search").fill(worker_profile["Shift"])
#             await page.locator("#s2id_autogen14_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #pf details
#             await page.get_by_role("link", name="Please Select").first.click()
#             await page.locator("#s2id_autogen59_search").fill(worker_profile["PF Type"])
#             await page.locator("#s2id_autogen59_search").press("Enter")
#             await page.get_by_role("textbox", name="PF Member ID*").fill(worker_profile["PF Member ID"])
#             await page.get_by_role("textbox", name="UAN *").fill( worker_profile["UAN"])
#             await page.wait_for_timeout(2000)
#             #blood group
#             await page.get_by_role("link", name="Please Select").first.click()
#             await page.locator("#s2id_autogen29_search").fill(worker_profile["Blood Group"])
#             await page.locator("#s2id_autogen29_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #work order
#             await page.locator("#s2id_WorkOrder > .select2-choice").click()
#             await page.locator("#s2id_autogen20_search").fill(worker_profile["Work Order"])
#             await page.locator("#s2id_autogen20_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #manpower type
#             await page.locator("#s2id_WorkOrderSubType > .select2-choice").click()
#             await page.locator("#s2id_autogen32_search").fill(worker_profile["Manpower Type"])
#             await page.locator("#s2id_autogen32_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #hight pass
#             await page.locator("#ISHeightPassRequired").click()
#             await page.wait_for_timeout(1000)
#             #emergency contact number
#             await page.locator("#EmergencyContactNo").fill(worker_profile["Emergency Contact Number"])
#             await page.wait_for_timeout(1000)
#             #bank details
#             await page.get_by_role("link", name="Please Select").first.click()
#             await page.locator("#s2id_autogen28_search").fill(worker_profile["Bank Name"])
#             await page.locator("#s2id_autogen28_search").press("Enter")
#             await page.locator("#BankAccountNo").fill(worker_profile["Bank Account Number"])
#             await  page.locator("#IFSCNo").fill(worker_profile["IFSC Code"])
#             await page.wait_for_timeout(2000)
#             #qualification
#             await page.locator("#s2id_Qualification").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen5_search").fill("below")
#             await page.locator("#s2id_autogen5_search").press("Enter")
#             await page.get_by_role("textbox", name="Qualification Grade").fill("1st class")
#             await page.wait_for_timeout(2000)
#             #nomini details
#             await page.get_by_role("textbox", name="Nominee Name *").fill(worker_profile["Nominee Name"])
#             await page.get_by_role("textbox", name="Nominee Relation").fill(worker_profile["Nominee Relation"])
#             await page.wait_for_timeout(2000)
#             #nationality
#             await page.locator("#s2id_Nationality").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen46_search").fill(worker_profile["Nationality"])
#             await page.locator("#s2id_autogen46_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #esic
#             await page.get_by_role("link", name="Please Select").first.click()
#             await page.locator("#s2id_autogen49_search").fill(worker_profile["Insurance Type"])
#             await page.locator("#s2id_autogen49_search").press("Enter")
#             await page.locator("#ESIC").fill(worker_profile["ESIC Number"]
# )
#             await page.wait_for_timeout(2000)
#             #experience
#             await page.locator("#Experienceyrs").fill(worker_profile["Experience Years"])
#             await page.locator("#Experiencemon").fill(worker_profile["Experience Months"])
#             await page.wait_for_timeout(2000)
#             #living stay
#             await page.locator("#s2id_LivingStay > .select2-choice").click()
#             await page.locator("#s2id_autogen39_search").fill(worker_profile["Living Stay"])
#             await page.locator("#s2id_autogen39_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #famili planing
#             await page.locator("#s2id_FamilyPlanning").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen40_search").fill(worker_profile["Family Planning"])
#             await page.locator("#s2id_autogen40_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #children details
#             await page.locator("#s2id_NumberOfChildren").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen45_search").fill(worker_profile["Number Of Children"])
#             await page.locator("#s2id_autogen45_search").press("Enter")
            
#             #religion
#             await page.locator("#s2id_Religion").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen51_search").fill(worker_profile["Religion"])
#             await page.locator("#s2id_autogen51_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #caste selection
#             await page.get_by_text("Caste * Please Select").click()
#             await page.locator("#s2id_autogen52_search").fill(worker_profile["Caste"])
#             await page.locator("#s2id_autogen52_search").press("Enter")
#             await page.wait_for_timeout(2000)
#             #police verification
#             await page.locator("#s2id_PoliceVerification").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen53_search").fill(worker_profile["Police Verification"])
#             await page.locator("#s2id_autogen53_search").press("Enter")
#             #mobile allow
#             await page.locator("#s2id_MobileAllowed").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen54_search").fill(worker_profile["Mobile Allowed"])
#             await page.locator("#s2id_autogen54_search").press("Enter")
#             #land type
#             await page.get_by_text("Land Type Please Select Land").click()
#             await page.locator("#s2id_autogen55_search").fill( worker_profile["Land Type"])
#             await page.locator("#s2id_autogen55_search").press("Enter")
#             #week off
#             await page.locator("#DivWeekoff1").get_by_role("link", name="Please Select").click()
#             await page.locator("#s2id_autogen30_search").fill(worker_profile["Week Off"])
#             await page.locator("#s2id_autogen30_search").press("Enter")
#             #skill catagory
#             await page.locator("#s2id_SkillCategory > .select2-choice").click()
#             await page.locator("#s2id_autogen31_search").fill( worker_profile["Skill Category"])
#             await page.locator("#s2id_autogen31_search").press("Enter")
#             #vaccine details
#             await page.get_by_text("Covid19 Vaccine Please Select").click()
#             await page.locator("#s2id_autogen50_search").fill(worker_profile["Covid19 Vaccine"])
#             await page.locator("#s2id_autogen50_search").press("Enter")
#             #wage information
#             await page.get_by_text("Wage Type* Please Select Wage").click()
#             await page.locator("#s2id_autogen56_search").fill(worker_profile["Wage Type"])
#             await page.locator("#s2id_autogen56_search").press("Enter")
#             await page.get_by_role("spinbutton", name="Amount*").fill(worker_profile["Amount"])
#             await page.get_by_role("spinbutton", name="Minimum Wages Per Day*").fill(worker_profile["Minimum Wages Per Day"])
#             await page.locator("#WageSpecialAllowance").fill(worker_profile["Wage Special Allowance"])
#             await page.wait_for_timeout(2000)
#             #present address
#             await page.get_by_text("Present Country* Please").click()
#             await page.locator("#s2id_autogen36_search").fill(worker_profile["Present Country"])
#             await page.locator("#s2id_autogen36_search").press("Enter")
#             await page.wait_for_timeout(1000)
#             await page.get_by_text("Present State* Please").click()
#             await page.locator("#s2id_autogen35_search").fill(worker_profile["Present State"])
#             await page.locator("#s2id_autogen35_search").press("Enter")
#             await page.wait_for_timeout(1000)
#             await page.get_by_text("Present District Present").click()
#             await page.locator("#s2id_autogen61_search").fill(worker_profile["Present District"])
#             await page.locator("#s2id_autogen61_search").press("Enter")
#             await page.locator("#PresAddress").fill(worker_profile["Present Address"])
#             await page.locator("#PresentVillage").fill(worker_profile["Present Village"])
#             await page.get_by_role("textbox", name="Present Village* Present").fill(worker_profile["Present Tehsil"])
#             await page.get_by_role("textbox", name="Present Post*").fill(worker_profile["Present Post"])
#             await page.locator("#PresPincode").fill(worker_profile["Present Pincode"]
# )
#             # same as present addres 
#             # await page.locator("#chkSameAsPresent").click()
#             #permanent address
#             await page.get_by_text("Permanent Country Please").click()
#             await page.locator("#s2id_autogen37_search").fill(worker_profile["Permanent Country"])
#             await page.locator("#s2id_autogen37_search").press("Enter")
#             await page.wait_for_timeout(1000)
#             await page.get_by_text("Permanent State* Permanent").click()
#             await page.locator("#s2id_autogen38_search").fill(worker_profile["Permanent State"])
#             await page.locator("#s2id_autogen38_search").press("Enter")
#             await page.wait_for_timeout(1000)
#             await page.get_by_text("Permanent District* Permanent").click()
#             await page.locator("#s2id_autogen60_search").fill(worker_profile["Permanent District"])
#             await page.locator("#s2id_autogen60_search").press("Enter")
#             await page.get_by_role("textbox", name="Permanent Address").fill(worker_profile["Permanent Address"])
#             await page.get_by_role("textbox", name="Permanent Village*").fill(worker_profile["Permanent Village"])
#             await page.get_by_role("textbox", name="Permanent Tehsil*").fill(worker_profile["Permanent Tehsil"])
#             await page.get_by_role("textbox", name="Permanent Post*").fill(worker_profile["Permanent Post"])
#             await page.locator("#PrmPincode").fill(worker_profile["Permanent Pincode"])
            #choose picture
            # await page.get_by_role("button", name="Choose File").set_input_files("images\Screenshot 2026-11-25 114113.png")

            # #select documentupload
            #     # adhar
            # await page.locator("#s2id_Document > .select2-choice").click()
            # await page.locator("#s2id_autogen27_search").fill("adhar")
            # await page.locator("#s2id_autogen27_search").press("Enter")
            # await page.get_by_text("Upload Document *").set_input_files("images\Khageswar adhar.pdf")
            # await page.get_by_title("Upload Document").click()
            #     #esi
            # await page.locator("#s2id_Document > .select2-choice").click()
            # await page.locator("#s2id_autogen27_search").fill("esi")
            # await page.locator("#s2id_autogen27_search").press("Enter")
            # await page.get_by_text("Upload Document *").set_input_files("images\KHAGESWAR PRADHAN esic.pdf")
            # await page.get_by_title("Upload Document").click()
            #     #pf
            # await page.locator("#s2id_Document > .select2-choice").click()
            # await page.locator("#s2id_autogen27_search").fill("UAN")
            # await page.locator("#s2id_autogen27_search").press("Enter")
            # await page.get_by_text("Upload Document *").set_input_files("images\KHAGESWAR PRADHAN pf.pdf")
            # await page.get_by_title("Upload Document").click()
            #     #offer latter
            # await page.locator("#s2id_Document > .select2-choice").click()
            # await page.locator("#s2id_autogen27_search").fill("salary proof")
            # await page.locator("#s2id_autogen27_search").press("Enter")
            # await page.get_by_text("Upload Document *").set_input_files("images\khageswar off.pdf")
            # await page.get_by_title("Upload Document").click()
            #      #bank
            # await page.locator("#s2id_Document > .select2-choice").click()
            # await page.locator("#s2id_autogen27_search").fill("bank passbook")
            # await page.locator("#s2id_autogen27_search").press("Enter")
            # await page.get_by_text("Upload Document *").set_input_files("images\Bank account khageswar.pdf")
            # await page.get_by_title("Upload Document").click()
            # await page.wait_for_timeout(4000)
            # await page.get_by_text("Add Worker Worker Type*").screenshot(
            #     path="uploads/captcha.png")
            # await page.get_by_role("button", name="    Save").click()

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