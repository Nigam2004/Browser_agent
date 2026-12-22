from app.services.date_picker import select_date_picker
async def mantra_doc_loader(page,worker_profile:dict):
        try:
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
        