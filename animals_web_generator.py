import json


def load_data(file_path):
    """ Loads data from animals_data.json file """
    with open(file_path, "r") as handle:
        return json.load(handle)


def load_template_string():
    """ Loads html template animals_template.html """
    template_string = open("animals_template.html").read()
    return template_string


def create_animal_data_str(animals_lst, skin_type):
    """ Create a string File with animals data: name, diet, location, typ """
    animal_data_string = ""
    for animal in animals_lst:
        if animal['characteristics']['skin_type'] == skin_type:
            animal_data_string += serialize_animal(animal)
    return animal_data_string


def serialize_animal(animal_obj):
    try:
        output = ""
        output += '<li class="cards__item">'
        output += f'<div class="card__title">{animal_obj['name']}</div><br/>'
        output += f"<strong>Scientific Name:</strong> {animal_obj['taxonomy']['scientific_name']}<br/>"
        output += '<p class="card__text">'
        output += f'<strong>Diet:</strong> {animal_obj['characteristics']['diet']}<br/>'
        output += f'<strong>Location:</strong> {animal_obj['locations'][0]}<br/>'
        output += f"<strong>Type:</strong> {animal_obj['characteristics']['type']}<br/>"
        output += f"<strong>Color:</strong> {animal_obj['characteristics']['color']}<br/>"
        output += f"<strong>Skin Type:</strong> {animal_obj['characteristics']['skin_type']}<br/>"
        output += '</p>'
        output += '</li>'
    except:KeyError
    return output


def replace_animal_data(old_string, new_string):
    """ replace Placeholder with actual animal datas """
    new_data_string = old_string.replace("__REPLACE_ANIMALS_INFO__", new_string)
    return new_data_string


def create_new_html(update_data_string):
    """ create html file with actual animals data """
    with open(r"animals.html", "w") as new_html_data:
        new_html_data.write(update_data_string)


def show_skin_type(animals_data):
    skin_lst = []
    for animal in animals_data:
        skin_lst.append(animal['characteristics']['skin_type'])
        skin_menu = set(skin_lst)
    print(skin_menu)

def main():
    animals_data = load_data('animals_data.json')
    show_skin_type(animals_data)
    skintype_input = input("Enter a skin_type for skin_type-HTML: ")

    update_data_string = replace_animal_data(load_template_string(), create_animal_data_str(animals_data, skintype_input))
    create_new_html(update_data_string)


if __name__ == "__main__":
    main()
