from itertools import batched
with open('it_company.csv', 'r', encoding='utf-8') as file:
    lines = file.read().splitlines()
for chunk in batched(lines, 5):
    for line in chunk:
        print(line)
    input('Press Enter key...')
