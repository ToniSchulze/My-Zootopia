import json

def load_data(file_path):
  """ Loads data from animals_data.json file """
  with open(file_path, "r") as handle:
    return json.load(handle)


def show_data_animal(animals_lst):
    """ Show animals name, diet, first location and type """
    for animals in animals_data:
        try:
            print(f"Name: {animals['name']}")
            print(f"Diet: {animals['characteristics']['diet']}")
            print(f"Loction: {animals['locations'][0]}")
            print(f"Type: {animals['characteristics']['type']}")
            print()
        except KeyError:
            continue
animals_data = load_data('animals_data.json')
print(show_data_animal(animals_data))



