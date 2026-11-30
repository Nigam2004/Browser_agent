from app.services.date_picker import select_date_picker
async def mantra_partial_selectors(page):
        try:
            #doj date picker
            await select_date_picker(page, "12/11/2026","#DOJ")
            #marital status selection
            await page.locator("#s2id_MaritalStatus").get_by_role("link", name="Please Select").click()
            await page.get_by_role("combobox", name="Marital Status*").click()
            await page.get_by_role("combobox", name="Marital Status*").fill("married")
            await page.get_by_role("combobox", name="Marital Status*").press("Enter")
            #princple employer
            await page.locator("#divCompCode").get_by_role("link", name="Please Select").click()
            await page.locator("#s2id_autogen10_search").fill("jindal steel odisha")
            await page.locator("#s2id_autogen10_search").press("Enter")
            await page.wait_for_timeout(2000)
            #plantd details
            await page.locator("#s2id_Plant > .select2-choice").click()
            await page.get_by_role("combobox", name="PlantPlant*Height Pass").fill("iron")
            await page.get_by_role("combobox", name="PlantPlant*Height Pass").press("Enter")
            await page.wait_for_timeout(2000)
            #entity type
            await page.locator("#divEntityType").get_by_role("link", name="Please Select").click()
            await page.locator("#s2id_autogen6_search").fill("worker")
            await page.locator("#s2id_autogen6_search").press("Enter")
            await page.wait_for_timeout(2000)
            #designation
            await page.locator("#s2id_Designation > .select2-choice").click()
            await page.get_by_role("combobox", name="Designation", exact=True).fill("hr")
            await page.get_by_role("combobox", name="Designation", exact=True).press("Enter")
            await page.wait_for_timeout(2000)
            #shift
            await page.locator("#s2id_Shift > .select2-choice").click()
            await page.locator("#s2id_autogen14_search").fill("g")
            await page.locator("#s2id_autogen14_search").press("Enter")
            await page.wait_for_timeout(2000)
            #pf details
            await page.get_by_role("textbox", name="PF Member ID*").fill("APKKP16079000000010265")
            await page.wait_for_timeout(2000)
            #work order
            await page.locator("#s2id_WorkOrder > .select2-choice").click()
            await page.locator("#s2id_autogen20_search").fill("4097004978")
            await page.locator("#s2id_autogen20_search").press("Enter")
            await page.wait_for_timeout(2000)
            #manpower type
            await page.locator("#s2id_WorkOrderSubType > .select2-choice").click()
            await page.locator("#s2id_autogen32_search").fill("Approved Manpower")
            await page.locator("#s2id_autogen32_search").press("Enter")
            await page.wait_for_timeout(2000)
            #hight pass
            await page.locator("#ISHeightPassRequired").click()
            await page.wait_for_timeout(1000)
            #emergency contact number
            await page.locator("#EmergencyContactNo").fill("8511283107")
            await page.wait_for_timeout(1000)
            #bank details
            await page.locator("#s2id_BankName > .select2-choice").click()
            await page.locator("#s2id_autogen28_search").fill("Karnataka Bank")
            await page.locator("#s2id_autogen28_search").press("Enter")
            await page.locator("#BankAccountNo").fill("0332500101244201")
            await  page.locator("#IFSCNo").fill("KARB0000033")
            await page.wait_for_timeout(2000)
            #qualification
            await page.get_by_text("Qualification * Graduation").click()
            await page.locator("#s2id_autogen5_search").fill("below")
            await page.locator("#s2id_autogen5_search").press("Enter")
            await page.get_by_role("textbox", name="Qualification Grade").fill("1st class")
            await page.wait_for_timeout(2000)
            #nomini details
            await page.get_by_role("textbox", name="Nominee Name *").fill("babu bisoyi")
            await page.get_by_role("textbox", name="Nominee Relation").fill("father")
            await page.wait_for_timeout(2000)
            #nationality
            await page.get_by_text("Nationality* Indian").click()
            await page.locator("#s2id_autogen46_search").fill("india")
            await page.locator("#s2id_autogen46_search").press("Enter")
            await page.wait_for_timeout(2000)
            #esic
            await page.get_by_text("Covered Under ESIC/WC ESIC").click()
            await page.locator("#s2id_autogen49_search").fill("esic")
            await page.locator("#s2id_autogen49_search").press("Enter")
            await page.locator("#ESIC").fill("4405162783")
            await page.wait_for_timeout(2000)
            # experience
            await page.locator("#Experienceyrs").fill("2")
            await page.locator("#Experiencemon").fill("2")
            await page.wait_for_timeout(2000)
            #living stay
            await page.locator("#s2id_LivingStay > .select2-choice").click()
            await page.locator("#s2id_autogen39_search").fill("rented")
            await page.locator("#s2id_autogen39_search").press("Enter")
            await page.wait_for_timeout(2000)
            #famili planing
            await page.get_by_text("Family Planning * No Family").click()
            await page.locator("#s2id_autogen40_search").fill("yes")
            await page.locator("#s2id_autogen40_search").press("Enter")
            await page.wait_for_timeout(2000)
            #children details
            await page.get_by_text("Number Of Children Please").click()
            await page.locator("#s2id_autogen45_search").fill("2")
            await page.locator("#s2id_autogen45_search").press("Enter")
            #police verification
            await page.get_by_text("Police Verification* No").click()
            await page.locator("#s2id_autogen53_search").fill("no")
            await page.locator("#s2id_autogen53_search").press("Enter")
            #mobile allow
            await page.get_by_text("Mobile Allowed* Yes Mobile").click()
            await page.locator("#s2id_autogen54_search").fill("no")
            await page.locator("#s2id_autogen54_search").press("Enter")
            #land type
            await page.get_by_text("Land Type Other Land Type").click()
            await page.locator("#s2id_autogen55_search").fill("other")
            await page.locator("#s2id_autogen55_search").press("Enter")
            #week off
            await page.locator("#DivWeekoff1").click()
            await page.locator("#s2id_autogen30_search").fill("sunday")
            await page.locator("#s2id_autogen30_search").press("Enter")
            #skill catagory
            await page.get_by_text("Skill Category * Skill").click()
            await page.locator("#s2id_autogen31_search").fill("skilled")
            await page.locator("#s2id_autogen31_search").press("Enter")
            #vaccine details
            await page.get_by_text("Covid19 Vaccine Please Select").click()
            await page.locator("#s2id_autogen50_search").fill("covaxin")
            await page.locator("#s2id_autogen50_search").press("Enter")
            #wage information
            # await page.get_by_text("Wage Type* Please Select Wage").click()
            # await page.locator("#s2id_autogen56_search").fill("monthly")
            # await page.locator("#s2id_autogen56_search").press("Enter")
            # await page.get_by_role("spinbutton", name="Amount*").fill("20000")
            # await page.get_by_role("spinbutton", name="Minimum Wages Per Day*").fill("580")
            # await page.locator("#WageSpecialAllowance").fill("0")
            # await page.wait_for_timeout(2000)
            # #present address
            # await page.get_by_text("Present Country* Please").click()
            # await page.locator("#s2id_autogen36_search").fill("india")
            # await page.locator("#s2id_autogen36_search").press("Enter")
            # await page.wait_for_timeout(1000)
            # await page.get_by_text("Present State* Please").click()
            # await page.locator("#s2id_autogen35_search").fill("odisha")
            # await page.locator("#s2id_autogen35_search").press("Enter")
            # await page.wait_for_timeout(1000)
            # await page.get_by_text("Present District Present").click()
            # await page.locator("#s2id_autogen61_search").fill("angul")
            # await page.locator("#s2id_autogen61_search").press("Enter")
            # await page.locator("#PresAddress").fill("mathura,polasara")
            # await page.locator("#PresentVillage").fill("mathura")
            # await page.get_by_role("textbox", name="Present Village* Present").fill("polasara")
            # await page.get_by_role("textbox", name="Present Post*").fill("mathura")
            # await page.locator("#PresPincode").fill("761105")
            # # same as present addres 
            # # await page.locator("#chkSameAsPresent").click()
            # #permanent address
            # await page.get_by_text("Permanent Country Please").click()
            # await page.locator("#s2id_autogen37_search").fill("india")
            # await page.locator("#s2id_autogen37_search").press("Enter")
            # await page.wait_for_timeout(1000)
            # await page.get_by_text("Permanent State* Permanent").click()
            # await page.locator("#s2id_autogen38_search").fill("odisha")
            # await page.locator("#s2id_autogen38_search").press("Enter")
            # await page.wait_for_timeout(1000)
            # await page.get_by_text("Permanent District* Permanent").click()
            # await page.locator("#s2id_autogen60_search").fill("angul")
            # await page.locator("#s2id_autogen60_search").press("Enter")
            # await page.get_by_role("textbox", name="Permanent Address").fill("mathura,polasara")
            # await page.get_by_role("textbox", name="Permanent Village*").fill("mathura")
            # await page.get_by_role("textbox", name="Permanent Tehsil*").fill("polasara")
            # await page.get_by_role("textbox", name="Permanent Post*").fill("mathura")
            # await page.locator("#PrmPincode").fill("761105")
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
        