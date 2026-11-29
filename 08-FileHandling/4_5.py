with open('files.txt', 'r', encoding='utf-8') as file:
    for line in file:
        filename = line.strip()
        if '.' in filename and len(filename.rsplit('.', 1)[1]) == 4:
            print(filename)
