📁 Medical Records Validator

A Python-based validator for checking the structure and content of patient medical records.
This project demonstrates data validation, regex usage, and detailed error reporting.

📌 Features
✅ Validates:

Data structure (must be a list or tuple of dictionaries)

Required dictionary keys

patient_id

age

gender

diagnosis

medications

last_visit_id

Field-level constraints

patient_id: matches p\d+ (case-insensitive)

age: integer and ≥ 18

gender: "male" or "female" (case-insensitive)

diagnosis: string or None

medications: list of strings

last_visit_id: matches v\d+ (case-insensitive)

🧾 Error Reporting

Invalid records are reported with detailed messages in the form:

Unexpected format "<key>: <value>" at position <index>.


Example:

Unexpected format "patient_id: p1002" at position 1.
Unexpected format "last_visit_id: V2304" at position 3.

🧠 How It Works
find_invalid_records(...)

Checks each field of a record against its constraints and returns a list of invalid keys.

validate(data)

Ensures input is a list or tuple

Ensures each element is a dictionary

Confirms all required keys exist

Validates each field using find_invalid_records

Prints detailed error messages per field

Returns True if all records are valid, otherwise False

🧪 Example Usage

Run:

validate(medical_records)


This prints all validation errors found in the dataset.

📚 Included Example Dataset

medical_records contains sample patient dictionaries with intentional mistakes to demonstrate the validator’s output.

🚀 Running the Script

No external dependencies besides Python’s built-in re module.

Run with:

python validator.py


Or import into another script:

from validator import validate
validate(my_records)

💡 Use Cases

Data validation in ETL pipelines

Backend API input checking

Data cleaning before ML preprocessing

Form validation

Medical software prototyping