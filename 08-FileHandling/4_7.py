import csv
with open('clothing.csv', 'r', encoding='utf-8', newline='') as file:
    for row in csv.DictReader(file):
        price = float(row['Price'])
        stock = int(row['Stock_Quantity'])
        if price < 60 and stock < 40:
            print(f"{row['Product_ID']}: {row['Product_Name']} ({row['Category']}, {row['Size']}, {row['Color']}) - Price: {price}, Stock: {stock}")
