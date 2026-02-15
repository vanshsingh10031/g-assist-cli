import json


CONTACT_FILE = "data/contacts.json"


def get_contact_number(name):

    try:
        with open(CONTACT_FILE, "r") as file:
            contacts = json.load(file)

        # Case-insensitive search
        for contact_name in contacts:
            if contact_name.lower() == name.lower():
                return contacts[contact_name]

        return None

    except Exception as e:
        print("Error reading contacts:", e)
        return None
