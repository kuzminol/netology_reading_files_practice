def read_cook_book(file_name):
    cook_book = {}

    with open(file_name, encoding='utf-8') as file:
        while True:
            dish_name = file.readline().strip()

            if not dish_name:
                break

            ingredient_count = int(file.readline().strip())
            ingredients = []

            for _ in range(ingredient_count):
                ingredient_name, quantity, measure = (
                    file.readline().strip().split(' | ')
                )

                ingredients.append(
                    {
                        'ingredient_name': ingredient_name,
                        'quantity': int(quantity),
                        'measure': measure,
                    }
                )

            cook_book[dish_name] = ingredients
            file.readline()

    return cook_book


def get_shop_list_by_dishes(dishes, person_count, cook_book):
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            continue

        for ingredient in cook_book[dish]:
            ingredient_name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']

            if ingredient_name in shop_list:
                shop_list[ingredient_name]['quantity'] += quantity
            else:
                shop_list[ingredient_name] = {
                    'measure': measure,
                    'quantity': quantity,
                }

    return shop_list


def merge_files(file_names, result_file):
    files_data = []

    for file_name in file_names:
        with open(file_name, encoding='utf-8') as file:
            lines = file.readlines()

        files_data.append(
            {
                'file_name': file_name,
                'lines': lines,
                'line_count': len(lines),
            }
        )

    files_data.sort(
        key=lambda file_data: file_data['line_count']
    )

    with open(result_file, 'w', encoding='utf-8') as file:
        for file_data in files_data:
            file.write(f'{file_data["file_name"]}\n')
            file.write(f'{file_data["line_count"]}\n')
            file.writelines(file_data['lines'])

            if (
                file_data['lines']
                and not file_data['lines'][-1].endswith('\n')
            ):
                file.write('\n')


# Задача №1
cook_book = read_cook_book('recipes.txt')

print('COOK BOOK')
print(cook_book)


# Задача №2
shop_list = get_shop_list_by_dishes(
    ['Запеченный картофель', 'Омлет'],
    2,
    cook_book,
)

print('\nСПИСОК ПОКУПОК')
print(shop_list)


# Задача №3
file_names = [
    '1.txt',
    '2.txt',
    '3.txt',
]

merge_files(file_names, 'result.txt')

print('\nФайлы объединены в result.txt')
