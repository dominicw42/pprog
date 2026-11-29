class EBook:
    def __init__(self, title, author, total_pages):
        self.title = title
        self.author = author
        self.total_pages = total_pages
        self.current_page = 1
        self.is_open = False

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def next_page(self):
        if not self.is_open:
            print("Cannot turn page: the book is closed.")
            return
        if self.current_page < self.total_pages:
            self.current_page += 1

    def previous_page(self):
        if not self.is_open:
            print("Cannot turn page: the book is closed.")
            return
        if self.current_page > 1:
            self.current_page -= 1

    def read_pages(self, count):
        if not self.is_open:
            print("Cannot read pages: the book is closed.")
            return
        self.current_page = min(self.total_pages, self.current_page + count)

    def show_status(self):
        state = "open" if self.is_open else "closed"
        print(
            f"Title: '{self.title}', Author: {self.author}, "
            f"Pages: {self.total_pages}, Current page: {self.current_page} ({state})"
        )
