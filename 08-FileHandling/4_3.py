file_name = input('File name: ')
try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()
    lines = content.splitlines()
    print('Number of lines:', len(lines))
    print('Number of characters:', len(content))
    print('Number of words:', len(content.split()))
except FileNotFoundError:
    print('The file does not exist.')
