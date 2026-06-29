#!/usr/bin/env python3
import json


def read_raw_file(path: str):
    result_contacts = []

    with open(path, "r") as fp:
        raw_json = json.load(fp)
        contacts = raw_json.get("contacts").get("list")
        for contact in contacts:
            phone_number = normalize_phone(contact.get("phone_number"))
            first_name = contact.get("first_name")
            last_name = contact.get("last_name")

            full_name = f"{first_name} {last_name}".strip()

            result_contacts.append(
                {"full_name": full_name, "phone_number": phone_number}
            )
    return result_contacts


def normalize_phone(phone: str, default_country_code: str = "251") -> str:
    phone = (
        phone.strip()
        .replace(" ", "")
        .replace("-", "")
        .replace("(", "")
        .replace(")", "")
    )

    # Already in E.164 format
    if phone.startswith("+"):
        return phone

    # 00 prefix → replace with +
    if phone.startswith("00"):
        return "+" + phone[2:]

    # Local number (starts with 0) → strip leading 0, add default country code
    if phone.startswith("0"):
        return "+" + default_country_code + phone[1:]

    # No prefix at all → just add country code directly
    return "+" + default_country_code + phone


def save_correct_contact_list(contacts):
    output_file = "vcf_format.vcf"

    with open(output_file, "w+") as fp:
        for contact in contacts:
            fp.write("BEGIN:VCARD\n")
            fp.write("VERSION:3.0\n")
            fp.write(f"FN:{contact.get('full_name', '')}\n")
            fp.write(f"TEL:{contact.get('phone_number', '')}\n")
            fp.write(f"EMAIL:{contact.get('email', '')}\n")
            fp.write("END:VCARD\n\n")


if __name__ == "__main__":
    file_path = "./raw.json"
    read_contacts = read_raw_file(file_path)

    save_correct_contact_list(read_contacts)
