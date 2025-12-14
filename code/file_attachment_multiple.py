CONFIG = {
    "keywords": ["statement", "account statement", "e-statement", "bank statement"],
    "extensions": [".pdf"],
    "check_fields": ["subject", "from", "text"],
}

results = []
input_trigger = _input.all()


for item in input_trigger:
    json_data = item.get("json") or {}
    binary_data = item.get("binary") or {}

    # Get first attachment
    # attachment = binary_data.get("attachment_0")

    # Check if any field contains statement keywords
    is_statement = False
    for field in CONFIG["check_fields"]:
        value = str(json_data.get(field, "")).lower().strip()
        if any(keyword in value for keyword in CONFIG["keywords"]):
            is_statement = True
            break

    # Find PDF attachments
    pdf_binary = None
    pdf_filename = None

    for key, att in binary_data.items():
        if not key.startswith("attachment"):
            continue
        filename = str(att.get("fileName", "")).lower().strip()
        if any(filename.endswith(ext) for ext in CONFIG["extensions"]):
            pdf_binary = att
            pdf_filename = att.get("fileName", "document.pdf")
            break

    if is_statement and pdf_binary:
        results.append({
            "json": {
                "subject": json_data.get("subject", ""),
                "from": json_data.get("from", ""),
                "date": json_data.get("date", ""),
                "filename": pdf_filename
            },
            "binary": {
                "file": pdf_binary  # Keep binary data for HTTP Request
            }
        })

if not results:
    return [
        {
            "json": {
                "error": "No matching PDF statements found",
                "input": input_trigger
            },
         }
    ]

return results
