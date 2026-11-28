with open('countries.txt', 'r', encoding='utf-8') as file:
    for counter, line in enumerate(file, start=1):
        print(f'{counter}. {line}', end='')
