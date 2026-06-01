import json

# Opening JSON file
file = open("data/person_db.json")

# Loading the JSON File in a dictionary
person_data = json.load(file)

person_data

def load_person_data():
    """A Function that knows where the person database is and returns a dictionary with the persons"""
    file = open("data/person_db.json")
    person_data = json.load(file)
    return person_data

def get_person_list(person_data):
    """A Function that returns a list of all the names of the persons in the database"""
    person_list = []
    for person in person_data:
        person_list.append(person["firstname"] + " " + person["lastname"])
    return person_list

def get_picture_path(firstname, lastname):
    """A Function that returns the path to the picture of the person with the given name"""
    for person in person_data:
        if person["firstname"] == firstname and person["lastname"] == lastname:
            return person["picture_path"]
        
    else:
        return {}
