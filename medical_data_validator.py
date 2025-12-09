import re

# List of dictionaries for each patient
medical_records = [
    {
        'patient_id': 'P1001',
        'age': 34,
        'gender': 'Female',
        'diagnosis': 'Hypertension',
        'medications': ['Lisinopril'],
        'last_visit_id': 'V2301',
    },
    {
        'patient_id': 'p1002',
        'age': 47,
        'gender': 'male',
        'diagnosis': 'Type 2 Diabetes',
        'medications': ['Metformin', 'Insulin'],
        'last_visit_id': 'v2302',
    },
    {
        'patient_id': 'P1003',
        'age': 29,
        'gender': 'female',
        'diagnosis': 'Asthma',
        'medications': ['Albuterol'],
        'last_visit_id': 'v2303',
    },
    {
        'patient_id': 'p1004',
        'age': 56,
        'gender': 'Male',
        'diagnosis': 'Chronic Back Pain',
        'medications': ['Ibuprofen', 'Physical Therapy'],
        'last_visit_id': 'V2304',
    }
]

#list of constraints for each key in the dictionary
def find_invalid_records(
    patient_id, age, gender, diagnosis, medications, last_visit_id
):
    # Checks if key is a appropriate type, if it is then it will continue to see if it has another constraint if the key's value isn't the correct data type or doesn't pass the costraint, it stops it and prints False.
    constraints = {
        'patient_id': isinstance(patient_id, str) and re.fullmatch(r'p\d+', patient_id, re.IGNORECASE), #checks if patient_id is a string, add r before the string to tell python to treat the \ in \d+ literally as a raw string, then searches if it has the letter p in the string using re.fullmatch instead of re.search method because we don't want any extra string characters, we use \d right after p to see if it has any digit from 0-9 after the letter p in  patient_id and use + quantifier to add the rest of the corresponding numbers. We use re.IGNORECASE flag to make it case insensitive
        'age': isinstance(age, int) and age >= 18,
        'gender': isinstance(gender, str) and gender.lower() in ('male', 'female'),
        'diagnosis': isinstance(diagnosis, str) or diagnosis is None,
        'medications': isinstance(medications, list) and all([isinstance(i, str) for i in medications]), # Checks if the list of medicines is a list in the first place then uses a list comprehension to create a list of boolean variables saying if each element in the list is a string or not. use all() function to get one boolean answer instead of having a list of boolean answers
        'last_visit_id': isinstance(last_visit_id, str) and re.fullmatch(r'v\d+', last_visit_id, re.IGNORECASE)
    }

    return [key for key, value in constraints.items() if not value] # Here you print the key of the value that had a False value. Only prints if the constraint gave object a False boolean value


# Checks if the data is the right type and has the right keys
def validate(data):
    is_sequence = isinstance(data, (list, tuple)) # Checks if the data given is either a list or tuple

    # If it's not a list or tuple print error
    if not is_sequence:
        print('Invalid format: expected a list or tuple.')
        return False
        
    is_invalid = False # Flag for identifying is something is True or False

    # Creating a variable that consists a set of the keys from the dictionary of medical_records
    key_set = set(
        ['patient_id', 'age', 'gender', 'diagnosis', 'medications', 'last_visit_id']
    )
    
    # Goes through each dictionary in the data and indexes them. If the object is not a dictionary it prints an error
    for index, dictionary in enumerate(data):
        if not isinstance(dictionary, dict):
            print(f'Invalid format: expected a dictionary at position {index}.')
            is_invalid = True # using this instead of return False because it allows the program to tell you each line that has an error
            continue

        # checks the keys of the dictionary, turns it into a set and sees if it's the same as the the key_set above. Prints error if not the same
        if set(dictionary.keys()) != key_set:
            print(
                f'Invalid format: {dictionary} at position {index} has missing and/or invalid keys.'
            )
            is_invalid = True
            continue

        # This is calling the find_invalid_records function and ** is used to unpack the dictionaries and change the keys into parameters and values become arguments. You can run this same code at the end using print(find_invalid_records(**medical_records)) or print(find_invalid_records(**medical_records[0])) for specific dictionaries.
        invalid_records = find_invalid_records(**dictionary)

        #This checks each key in the invalid_record. Prints what key: value pair has an issue, and shows its index
        for key in invalid_records:
            print(f'Unexpected format "{key}: {dictionary[key]}" at position {index}.')
            is_invalid = True

    # Goes through all loops and conditionals and at the end if there was an invalid data entry it will execute the if condition and end the function or it will skip the if condition and print valid format.
    if is_invalid:
        return False
    print('Valid format.')
    return True


validate(medical_records)

