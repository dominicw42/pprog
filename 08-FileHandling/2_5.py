def add_product(file_name: str, product_name: str) -> None:
    with open(file_name, 'a', encoding='utf-8') as file:
        file.write(product_name + '\n')

product = ''
while product != '0':
    product = input('Enter product name (0 stops): ')
    if product == '0':
        break
    add_product('shopping_list.txt', product)
