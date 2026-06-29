# json_to_vcf

A small CLI utility that converts a JSON contact list into a `.vcf` (vCard) file, with automatic phone number normalization to E.164 format.

## Features

- Parses a structured JSON contact list
- Normalizes phone numbers to E.164 format (defaults to Ethiopia `+251`)
- Outputs a standard vCard 3.0 `.vcf` file importable by Google Contacts, iOS, Android, and most email clients

## Input Format

The utility expects a JSON file with the following structure:

```json
{
  "contacts": {
    "list": [
      {
        "first_name": "Abebe",
        "last_name": "Kebede",
        "phone_number": "0911234567",
        "email": "abebe@example.com"
      }
    ]
  }
}
```

## Output

A `vcf_format.vcf` file in the working directory:

```
BEGIN:VCARD
VERSION:3.0
FN:Abebe Kebede
TEL:+251911234567
EMAIL:abebe@example.com
END:VCARD
```

## Phone Number Normalization

| Input format | Output |
|---|---|
| `+251911234567` | `+251911234567` (unchanged) |
| `00251911234567` | `+251911234567` |
| `0911234567` | `+251911234567` |
| `911234567` | `+251911234567` |

The default country code is `251` (Ethiopia). To change it, update `DEFAULT_COUNTRY_CODE` in `main.py`.

## Usage

```bash
# Place your JSON file in the project directory
cp /path/to/your/contacts.json ./raw.json

# Run the script
python main.py
```

The output file `vcf_format.vcf` will be created in the current directory.
