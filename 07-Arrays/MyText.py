# Modul MyText - funkcje do zabawy z tekstem

def word_count(text):
    # Rozbijamy tekst po spacjach i liczymy ile wyszlo slow
    return len(text.split())

def words_from_longest(text):
    # Sortujemy slowa po dlugosci od najdluzszego do najkrotszego
    words = text.split()
    return sorted(words, key=len, reverse=True)

def words_alphabetically(text):
    # Sortujemy slowa alfabetycznie (standardowe ASCII, jak w przykladzie a, An, apple...)
    words = text.split()
    return sorted(words)
