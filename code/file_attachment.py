results = []
input_trigger = _input.all()

for item in input_trigger:
    json_data = item.get("json") or {}
    binary_data = item.get("binary") or {}

    # Get first attachment
    attachment = binary_data.get("attachment_0")

    if attachment:
        results.append({
            "json": json_data,
            "meta": {
                "subject": json_data.get("subject", ""),
                "from": json_data.get("from", ""),
                "date": json_data.get("date", ""),
            },
            "binary": {
              "data": attachment
            }
        })

if not results:
    print(input_trigger)
    return [{"json": {"error": "No attachment found"}}]

return results
