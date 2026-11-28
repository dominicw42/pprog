def read_from_file(name: str) -> str:
    with open(name, 'r', encoding='utf-8') as file:
        return file.read()

file_content = read_from_file('car_park.txt')
total = sum(int(line.strip()) for line in file_content.splitlines() if line.strip())
print('Total cars parked:', total)
