word_count = 0
with open('pets.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(line, end='')
        word_count += len(line.split())
print('\nNumber of words:', word_count)
