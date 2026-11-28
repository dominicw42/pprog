import csv
GENRE_TO_FILE = {'Fantasy': 'books_fantasy.txt', 'Historical': 'books_historical.txt', 'Romance': 'books_romance.txt', 'Classic': 'books_classic.txt'}

def load_books(file_path: str) -> list[dict[str, str]]:
    with open(file_path, 'r', encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file))

def filter_by_genre(books: list[dict[str, str]], genre_map: dict[str, str]) -> dict[str, list[str]]:
    grouped = {g: [] for g in genre_map}
    for b in books:
        g = b['Genre'].strip()
        if g in grouped:
            grouped[g].append(f"{b['Title'].strip()},{b['Author'].strip()},{g},{b['Year'].strip()}\n")
    return grouped

def save_genre_files(grouped: dict[str, list[str]], genre_map: dict[str, str]) -> None:
    for g, path in genre_map.items():
        with open(path, 'w', encoding='utf-8') as file:
            file.writelines(grouped[g])

def main() -> None:
    books = load_books('books.csv')
    save_genre_files(filter_by_genre(books, GENRE_TO_FILE), GENRE_TO_FILE)
    print('Saved genre files successfully.')

if __name__ == '__main__':
    main()
