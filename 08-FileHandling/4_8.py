with open('powers.txt', 'w', encoding='utf-8') as file:
    for n in range(1, 101):
        line = f'{n},{n ** 2},{n ** 3}'
        print(line)
        file.write(line + '\n')
