
from pathlib import Path
from app.services.browser_sessions import get_session
DOCUMENT_TYPE_MAPPING = {
    "aadhaar": "adhar",
    "bank_passbook": "bank passbook",
    "offer_letter": "salary proof",
    "esic": "esi",
    "pf_uan": "UAN",
}


async def select_document_type(page, document_name: str):

    # Open document dropdown
    await page.locator(
        "#s2id_Document > .select2-choice"
    ).click()

    # Find the currently active Select2 search input
    search_input = page.locator(
        ".select2-drop-active input.select2-input"
    )

    await search_input.fill(document_name)

    # Select matching option
    option = page.locator(
        ".select2-drop-active .select2-result-label"
    ).filter(has_text=document_name)

    await option.last.click()


async def mantra_doc_loader(state):
    thread_id=state.get("thread_id")
    image_path = state.get("image_path")
    documents = state.get("documents", [])
    session = get_session(thread_id)
    page = session.page

    try:

        # Upload worker photograph if provided
        if image_path:

            image_file = Path(image_path)

            if not image_file.is_file():
                raise FileNotFoundError(image_file)

            # Verify the image input selector on your portal
            file_inputs = page.locator(
                'input[type="file"]'
            )

            await file_inputs.first.set_input_files(
                str(image_file.resolve())
            )

        # Process all documents dynamically
        for document in documents:

            document_type = document.get("document_type")
            file_path = document.get("path")

            # Validate document type
            portal_document_name = DOCUMENT_TYPE_MAPPING.get(
                document_type
            )

            if not portal_document_name:
                raise ValueError(
                    f"Unsupported document type: {document_type}"
                )

            # Validate PDF path
            pdf_file = Path(file_path)

            if not pdf_file.is_file():
                raise FileNotFoundError(
                    f"Document not found: {pdf_file}"
                )

            print(f"Uploading: {document['filename']}")

            # Select document category
            await select_document_type(
                page,
                portal_document_name
            )

            # Upload PDF
            # Verify this selector points to the document file input
            file_inputs = page.locator(
                'input[type="file"]'
            )

            await file_inputs.last.set_input_files(
                str(pdf_file.resolve())
            )

            # Click upload button
            await page.get_by_title(
                "Upload Document"
            ).click()

            print(
                f"Uploaded successfully: {document['filename']}"
            )

        # Wait for upload processing
        await page.wait_for_timeout(3000)

        # Take screenshot for verification
        await page.screenshot(
            path="uploads/document_upload_completed.png"
        )

        # Save worker
        await page.get_by_role(
            "button",
            name="   Save"
        ).click()

        print("All documents processed.")

        return {
            "success": True,
            "uploaded_documents": len(documents)
        }

    except Exception as exc:

        print("Document upload error:", str(exc))

        raise
