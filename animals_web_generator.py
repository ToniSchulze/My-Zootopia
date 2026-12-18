import json


def load_data(file_path):
  """ Loads data from animals_data.json file """
  with open(file_path, "r") as handle:
    return json.load(handle)


def load_template_string():
    """ Loads html template animals_template.html """
    template_string = open("animals_template.html").read()
    return template_string


def create_animal_data_str(animals_lst):
    """ Create a string File with animals data: name, diet, location, typ """
    animal_data_string = ""
    for animals in animals_lst:
        try: # append information to each string
            animal_data_string += '<li class="cards__item">'
            animal_data_string += f'<div class="card__title">{animals['name']}</div>'
            animal_data_string += '<p class="card__text">'
            animal_data_string += f'<strong>Diet:</strong> {animals['characteristics']['diet']}<br/>'
            animal_data_string += f'<strong>Location:</strong> {animals['locations'][0]}<br/>'
            animal_data_string += f'<strong>Type:</strong> {animals['characteristics']['type']}<br/>'
            animal_data_string += '</p>'
            animal_data_string += '</li>'
        except KeyError:
            continue
    return animal_data_string


def replace_animal_data(old_string, new_string):
    """ replace Placeholder with actual animal datas """
    new_data_string = old_string.replace("__REPLACE_ANIMALS_INFO__",new_string)
    return new_data_string


def create_new_html(update_data_string):
    """ create html file with actual animals data """
    with open(r"animals.html", "w") as new_html_data:
        new_html_data.write(update_data_string)


def show_data_animal(animals_lst):
    """ Show animals name, diet, first location and type """
    for animals in animals_lst:
        try:
            print(f"Name: {animals['name']}")
            print(f"Diet: {animals['characteristics']['diet']}")
            print(f"Loction: {animals['locations'][0]}")
            print(f"Type: {animals['characteristics']['type']}")
            print()
        except KeyError:
            continue


animals_data = load_data('animals_data.json')
#print(show_data_animal(animals_data))
#load_template()
#print(create_animal_data_str(animals_data))
update_data_string = replace_animal_data(load_template_string(),create_animal_data_str(animals_data))
create_new_html(update_data_string)

