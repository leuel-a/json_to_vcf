#!/usr/bin/env python3
import json
import re

DEFAULT_COUNTRY_CODE = "251"
OUTPUT_FILE = "vcf_format.vcf"


def normalize_phone(phone: str, country_code: str = DEFAULT_COUNTRY_CODE) -> str:
    phone = re.sub(r"[\s\-()]", "", phone.strip())

    if phone.startswith("+"):
        return phone
    if phone.startswith("00"):
        return "+" + phone[2:]
    if phone.startswith("0"):
        return f"+{country_code}{phone[1:]}"
    return f"+{country_code}{phone}"


def parse_contact(raw: dict) -> dict:
    first = raw.get("first_name", "")
    last = raw.get("last_name", "")
    return {
        "full_name": f"{first} {last}".strip(),
        "phone_number": normalize_phone(raw.get("phone_number", "")),
    }


def read_contacts(path: str) -> list[dict]:
    with open(path) as f:
        contacts = json.load(f)["contacts"]["list"]
    return [parse_contact(c) for c in contacts]


def write_vcf(contacts: list[dict], output_path: str = OUTPUT_FILE) -> None:
    with open(output_path, "w") as f:
        for c in contacts:
            f.write(
                "BEGIN:VCARD\n"
                "VERSION:3.0\n"
                f"FN:{c.get('full_name', '')}\n"
                f"TEL:{c.get('phone_number', '')}\n"
                f"EMAIL:{c.get('email', '')}\n"
                "END:VCARD\n\n"
            )


if __name__ == "__main__":
    contacts = read_contacts("./raw.json")
    write_vcf(contacts)
