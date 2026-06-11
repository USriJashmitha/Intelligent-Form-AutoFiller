def map_to_form(data):

    return {
        "Full Name": data.get("name", ""),
        "Email": data.get("email", ""),
        "Phone Number": data.get("phone", "")
    }