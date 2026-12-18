import json

def load_data(file_path):
  """ Loads data from animals_data.json file """
  with open(file_path, "r") as handle:
    return json.load(handle)


def show_data_animal(animals_lst):
    """ Show animals name, diet, first location and type """
    for animals in animals_data:
        for animal in animals:
            print(animals['name'])
            print(animals['characteristics']['diet'])
            print(animals['locations'][0])
            print(animals['characteristics']['type'])


animals_data = load_data('animals_data.json')
try:
    print(show_data_animal(animals_data))
except: KeyError
