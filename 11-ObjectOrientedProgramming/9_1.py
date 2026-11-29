from ebook import EBook


def main():
    book = EBook("Clean Code", "Robert C. Martin", 464)
    book.open()
    book.show_status()

    book.read_pages(12)
    book.next_page()
    book.show_status()

    book.close()
    book.read_pages(5)


if __name__ == "__main__":
    main()
