import re

def extract_info(text):

    emails = re.findall(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
        text
    )

    phones = re.findall(
        r'\b\d{10}\b',
        text
    )

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    name = lines[0] if lines else ""

    return {
        "name": name,
        "email": emails[0] if emails else "",
        "phone": phones[0] if phones else ""
    }