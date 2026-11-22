def _bubble_sort(arr):
    # Pomocnicza funkcja do sortowania na kopii listy
    res = list(arr)
    n = len(res)
    for i in range(n):
        for j in range(0, n - i - 1):
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
    return res

def second_largest(arr):
    # Sortujemy rosnaco i bierzemy przedostatni element
    sorted_arr = _bubble_sort(arr)
    return sorted_arr[-2]

def min_max_diff(arr):
    # Roznica miedzy najwieksza a najmniejsza wartoscia
    sorted_arr = _bubble_sort(arr)
    return sorted_arr[-1] - sorted_arr[0]

def median(arr):
    # Mediana to srodkowy element po posortowaniu
    sorted_arr = _bubble_sort(arr)
    n = len(sorted_arr)
    mid = n // 2
    if n % 2 == 1:
        return sorted_arr[mid]
    else:
        return (sorted_arr[mid - 1] + sorted_arr[mid]) / 2

def min_max_array(arr):
    # Zwraca dwuelementowa tablice [min, max]
    sorted_arr = _bubble_sort(arr)
    return [sorted_arr[0], sorted_arr[-1]]

def array_to_minus_string(arr):
    # Skleja elementy tablicy w jeden napis rozdzielony minusem
    return "-".join(str(x) for x in arr)
