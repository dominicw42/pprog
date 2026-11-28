import csv

provinces = {}
counts = {}

with open('province.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        letter = row['Letter'].strip()
        name = row['Name'].strip()
        provinces[letter] = name
        counts[name] = 0

with open('vehicle.txt', 'r', encoding='utf-8') as f:
    for line in f:
        plate = line.strip()
        if plate:
            first_letter = plate[0].upper()
            if first_letter in provinces:
                province_name = provinces[first_letter]
                counts[province_name] += 1

for province, count in counts.items():
    print(f"{province}: {count}")
