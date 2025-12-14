CONFIG = {
    "keywords": ["statement", "account statement", "e-statement", "bank statement"],
    "extensions": [".pdf"],
    "check_fields": ["subject", "from", "text"],
}


def get_is_statement(json_data):
    """
    Docstring for get_is_statement

    :param json_data: Description
    """
    is_statement = False
    for field in CONFIG["check_fields"]:
        value = str(json_data.get(field, "")).lower().strip()
        if any(keyword in value for keyword in CONFIG["keywords"]):
            is_statement = True
            break
    return is_statement


def get_is_pdf(binary_data):
    """
    Docstring for get_is_pdf

    :param binary_data:
    """
    is_pdf = False
    pdf_file = None
    for key, att in binary_data.items():
        if not key.startswith("attachment"):
            continue
        filename = str(att.get("fileName", "")).lower().strip()
        if any(filename.endswith(ext) for ext in CONFIG["extensions"]):
            pdf_file = att
            is_pdf = True
            break

    return is_pdf, pdf_file


def apply_filter(input_trigger):
    """
    Docstring for apply_filter

    :param input_trigger: input from IMAP trigger
    """

    results = []

    for item in input_trigger:
        json_data = item.get("json") or {}
        binary_data = item.get("binary") or {}

        # Get first attachment
        attachment = binary_data.get("attachment_0")

        # Check if any field contains statement keywords
        is_statement = get_is_statement(json_data= json_data)
        is_pdf, pdf_file = get_is_pdf(binary_data= binary_data)

        if is_statement and is_pdf:
            results.append({
                # "json": json_data,
                "json": {
                    "subject": json_data.get("subject", ""),
                    "from": json_data.get("from", ""),
                    "date": json_data.get("date", ""),
                },
                "binary": {
                    "data": attachment,
                    # "pdf_file" : pdf_file
                }
            })

    if not results:
        return [
            {
                "json": {
                    "error": "No matching PDF statements found",
                    "input": input_trigger
                }
            }
        ]

    return results



results = apply_filter(input_trigger = _input.all())
return results
