
from app.services.date_picker import select_date_picker
async def mantra_partial_selectors(page,worker_profile:dict):
        try:
            #doj date picker
            await select_date_picker(page, worker_profile["Date Of Joining"],"#DOJ")
            #marital status selection
            await page.locator("#s2id_MaritalStatus").get_by_role("link", name="Please Select").click()
            await page.get_by_role("combobox", name="Marital Status*").click()
            await page.get_by_role("combobox", name="Marital Status*").fill(worker_profile["Marital Status"])
            await page.get_by_role("combobox", name="Marital Status*").press("Enter")
            #princple employer
            await page.locator("#divCompCode").get_by_role("link", name="Please Select").click()
            await page.locator("#s2id_autogen10_search").fill(worker_profile["Princple employer"])
            await page.locator("#s2id_autogen10_search").press("Enter")
            await page.wait_for_timeout(2000)
            #plantd details
            await page.locator("#s2id_Plant > .select2-choice").click()
            await page.get_by_role("combobox", name="PlantPlant*Height Pass").fill(worker_profile["Plant"])
            await page.get_by_role("combobox", name="PlantPlant*Height Pass").press("Enter")
            await page.wait_for_timeout(2000)
            #entity type
            await page.locator("#divEntityType").get_by_role("link", name="Please Select").click()
            await page.locator("#s2id_autogen6_search").fill(worker_profile["Entity Type"])
            await page.locator("#s2id_autogen6_search").press("Enter")
            await page.wait_for_timeout(2000)
            #designation
            await page.locator("#s2id_Designation > .select2-choice").click()
            await page.get_by_role("combobox", name="Designation", exact=True).fill(worker_profile["Designation"])
            await page.get_by_role("combobox", name="Designation", exact=True).press("Enter")
            await page.wait_for_timeout(2000)
            #shift
            await page.locator("#s2id_Shift > .select2-choice").click()
            await page.locator("#s2id_autogen14_search").fill(worker_profile["Shift"])
            await page.locator("#s2id_autogen14_search").press("Enter")
            await page.wait_for_timeout(2000)
            #pf details
            await page.get_by_role("textbox", name="PF Member ID*").fill(worker_profile["PF Member ID"])
            await page.wait_for_timeout(2000)
            #work order
            await page.locator("#s2id_WorkOrder > .select2-choice").click()
            await page.locator("#s2id_autogen20_search").fill(worker_profile["Work Order"])
            await page.locator("#s2id_autogen20_search").press("Enter")
            await page.wait_for_timeout(2000)
            #manpower type
            await page.locator("#s2id_WorkOrderSubType > .select2-choice").click()
            await page.locator("#s2id_autogen32_search").fill(worker_profile["Manpower Type"])
            await page.locator("#s2id_autogen32_search").press("Enter")
            await page.wait_for_timeout(2000)
            #hight pass
            await page.locator("#ISHeightPassRequired").click()
            await page.wait_for_timeout(1000)
            #emergency contact number
            await page.locator("#EmergencyContactNo").fill(worker_profile["Emergency Contact Number"])
            await page.wait_for_timeout(1000)
            #bank details
            await page.locator("#s2id_BankName > .select2-choice").click()
            await page.locator("#s2id_autogen28_search").press_sequentially(worker_profile["Bank Name"],delay=150)
            await page.locator("#s2id_autogen28_search").press("Enter")
            await page.locator("#BankAccountNo").fill(worker_profile["Bank Account Number"])
            await  page.locator("#IFSCNo").fill(worker_profile["IFSC Code"])
            await page.wait_for_timeout(2000)
            #qualification
            await page.get_by_text("Qualification * Graduation").click()
            await page.locator("#s2id_autogen5_search").fill("below")
            await page.locator("#s2id_autogen5_search").press("Enter")
            await page.get_by_role("textbox", name="Qualification Grade").fill("1st class")
            await page.wait_for_timeout(2000)
            #nomini details
            await page.get_by_role("textbox", name="Nominee Name *").fill(worker_profile["Nominee Name"])
            await page.get_by_role("textbox", name="Nominee Relation").fill(worker_profile["Nominee Relation"]
)
            await page.wait_for_timeout(2000)
            #nationality
            await page.get_by_text("Nationality* Indian").click()
            await page.locator("#s2id_autogen46_search").fill(worker_profile["Nationality"])
            await page.locator("#s2id_autogen46_search").press("Enter")
            await page.wait_for_timeout(2000)
            #esic
            await page.get_by_text("Covered Under ESIC/WC ESIC").click()
            await page.locator("#s2id_autogen49_search").press_sequentially(worker_profile["Insurance Type"],delay=150)
            await page.locator("#s2id_autogen49_search").press("Enter")
            await page.locator("#ESIC").fill( worker_profile["ESIC Number"])
            await page.wait_for_timeout(2000)
            # experience
            await page.locator("#Experienceyrs").fill(worker_profile["Experience Years"])
            await page.locator("#Experiencemon").fill(worker_profile["Experience Months"])
            await page.wait_for_timeout(2000)
            #living stay
            await page.locator("#s2id_LivingStay > .select2-choice").click()
            await page.locator("#s2id_autogen39_search").fill(worker_profile["Living Stay"])
            await page.locator("#s2id_autogen39_search").press("Enter")
            await page.wait_for_timeout(2000)
            #famili planing
            await page.get_by_text("Family Planning * No Family").click()
            await page.locator("#s2id_autogen40_search").fill(worker_profile["Family Planning"])
            await page.locator("#s2id_autogen40_search").press("Enter")
            await page.wait_for_timeout(2000)
            #children details
            await page.get_by_text("Number Of Children Please").click()
            await page.locator("#s2id_autogen45_search").fill(worker_profile["Number Of Children"])
            await page.locator("#s2id_autogen45_search").press("Enter")
            #police verification
            await page.get_by_text("Police Verification* No").click()
            await page.locator("#s2id_autogen53_search").fill(worker_profile["Police Verification"])
            await page.locator("#s2id_autogen53_search").press("Enter")
            #mobile allow
            await page.get_by_text("Mobile Allowed* Yes Mobile").click()
            await page.locator("#s2id_autogen54_search").fill(worker_profile["Mobile Allowed"])
            await page.locator("#s2id_autogen54_search").press("Enter")
            #land type
            await page.get_by_text("Land Type Other Land Type").click()
            await page.locator("#s2id_autogen55_search").fill(worker_profile["Land Type"])
            await page.locator("#s2id_autogen55_search").press("Enter")
            #week off
            await page.locator("#DivWeekoff1").click()
            await page.locator("#s2id_autogen30_search").fill(worker_profile["Week Off"])
            await page.locator("#s2id_autogen30_search").press("Enter")
            #skill catagory
            await page.get_by_text("Skill Category * Skill").click()
            await page.locator("#s2id_autogen31_search").fill(worker_profile["Skill Category"])
            await page.locator("#s2id_autogen31_search").press("Enter")
            #vaccine details
            await page.get_by_text("Covid19 Vaccine Please Select").click()
            await page.locator("#s2id_autogen50_search").fill(worker_profile["Covid19 Vaccine"])
            await page.locator("#s2id_autogen50_search").press("Enter")
            #wage information
            await page.locator("#s2id_WageType").click()
            await page.locator("#s2id_autogen56_search").press_sequentially(worker_profile["Wage Type"],delay=150)
            await page.locator("#s2id_autogen56_search").press("Enter")
            await page.get_by_role("spinbutton", name="Amount*").fill(worker_profile["Amount"])
            await page.get_by_role("spinbutton", name="Minimum Wages Per Day*").fill(worker_profile["Minimum Wages Per Day"])
            await page.locator("#WageSpecialAllowance").fill(worker_profile["Wage Special Allowance"])
            await page.wait_for_timeout(2000)
            # #present address
            await page.get_by_text("Present Country* Please").click()
            await page.locator("#s2id_autogen36_search").press_sequentially(worker_profile["Present Country"],delay=150)
            await page.locator("#s2id_autogen36_search").press("Enter")
            await page.wait_for_timeout(1000)
            await page.locator("#s2id_PresStateCode").click()
            await page.locator("#s2id_autogen35_search").press_sequentially(worker_profile["Present State"],delay=150)
            await page.locator("#s2id_autogen35_search").press("Enter")
            # await page.wait_for_timeout(1000)
            await page.get_by_text("Present District Present").click()
            await page.locator("#s2id_autogen61_search").press_sequentially(worker_profile["Present District"],delay=150)
            await page.locator("#s2id_autogen61_search").press("Enter")
            await page.locator("#PresAddress").fill(worker_profile["Present Address"])
            await page.locator("#PresentVillage").fill(worker_profile["Present Village"])
            await page.get_by_role("textbox", name="Present Village* Present").fill(worker_profile["Present Tehsil"])
            await page.get_by_role("textbox", name="Present Post*").fill(worker_profile["Present Post"])
            await page.locator("#PresPincode").fill(worker_profile["Present Pincode"])
            # # same as present addres 
            # # await page.locator("#chkSameAsPresent").click()
        
            #choose picture
            await page.get_by_role("button", name="Choose File").set_input_files("images\Screenshot 2026-11-25 114113.png")

            #select documentupload
                # adhar
            await page.locator("#s2id_Document > .select2-choice").click()
            await page.locator("#s2id_autogen27_search").fill("adhar")
            await page.locator("#s2id_autogen27_search").press("Enter")
            await page.get_by_text("Upload Document *").set_input_files("images\Khageswar adhar.pdf")
            await page.get_by_title("Upload Document").click()
                #esi
            await page.locator("#s2id_Document > .select2-choice").click()
            await page.locator("#s2id_autogen27_search").fill("esi")
            await page.locator("#s2id_autogen27_search").press("Enter")
            await page.get_by_text("Upload Document *").set_input_files("images\KHAGESWAR PRADHAN esic.pdf")
            await page.get_by_title("Upload Document").click()
                #pf
            await page.locator("#s2id_Document > .select2-choice").click()
            await page.locator("#s2id_autogen27_search").fill("UAN")
            await page.locator("#s2id_autogen27_search").press("Enter")
            await page.get_by_text("Upload Document *").set_input_files("images\KHAGESWAR PRADHAN pf.pdf")
            await page.get_by_title("Upload Document").click()
                #offer latter
            await page.locator("#s2id_Document > .select2-choice").click()
            await page.locator("#s2id_autogen27_search").fill("salary proof")
            await page.locator("#s2id_autogen27_search").press("Enter")
            await page.get_by_text("Upload Document *").set_input_files("images\khageswar off.pdf")
            await page.get_by_title("Upload Document").click()
                 #bank
            await page.locator("#s2id_Document > .select2-choice").click()
            await page.locator("#s2id_autogen27_search").fill("bank passbook")
            await page.locator("#s2id_autogen27_search").press("Enter")
            await page.get_by_text("Upload Document *").set_input_files("images\Bank account khageswar.pdf")
            await page.get_by_title("Upload Document").click()
            await page.wait_for_timeout(4000)
            await page.get_by_text("Add Worker Worker Type*").screenshot(
                path="uploads/captcha.png")
            await page.get_by_role("button", name="    Save").click()
        except Exception as exc:
                print("Portal automation error:", str(exc))
        