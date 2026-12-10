
async def inspect_complete_form(page):

    result = await page.evaluate("""
    () => {

        const elements = document.querySelectorAll(
            "input, select, textarea"
        );

        return Array.from(elements).map(el => {

            const label = document.querySelector(
                `label[for="${el.id}"]`
            );

            const select2 = el.tagName === "SELECT"
                ? document.querySelector(`#s2id_${el.id}`)
                : null;

            return {
                id: el.id,
                name: el.name,
                tag: el.tagName,
                type: el.type || null,

                label: label?.innerText.trim() || null,

                value: el.value,

                className: el.className,

                hidden: el.type === "hidden" ||
                        el.offsetParent === null,

                disabled: el.disabled,

                multiple: el.multiple || false,

                is_select2: !!select2,

                options: el.tagName === "SELECT"
                    ? Array.from(el.options).map(o => ({
                        text: o.textContent.trim(),
                        value: o.value
                    }))
                    : []
            };
        });
    }
    """)

    return result
