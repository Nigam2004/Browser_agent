async def find_field_by_label(page, field_label: str):

    labels = page.locator("label")

    for i in range(await labels.count()):

        label = labels.nth(i)

        actual_text = await label.inner_text()
        actual_text = actual_text.replace("*", "").strip().casefold()

        if actual_text != field_label.strip().casefold():
            continue

        # Find the HTML control associated with this label
        control_handle = await label.evaluate_handle("""
            label => {
                let control = label.control;

                if (!control) {
                    const container = label.closest(
                        '.form-group, .form-field, .form-control-group'
                    ) || label.parentElement;

                    control = container?.querySelector(
                        'input:not([type="hidden"]), textarea, select'
                    );
                }

                return control;
            }
        """)

        control = control_handle.as_element()

        if control is None:
            return None

        tag = await control.evaluate("(el) => el.tagName")
        field_id = await control.get_attribute("id")
        field_name = await control.get_attribute("name")

        return {
            "label": field_label,
            "tag": tag,
            "id": field_id,
            "name": field_name,
            "control": control
        }

    return None