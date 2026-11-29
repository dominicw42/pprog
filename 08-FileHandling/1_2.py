def read_from_file(name: str) -> str:
    with open(name, 'r', encoding='utf-8') as file:
        return file.read()

file_content = read_from_file('countries.txt')
for line in sorted(file_content.splitlines()):
    print(line)
