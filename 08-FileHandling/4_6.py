import csv
with open('it_company.csv', 'r', encoding='utf-8', newline='') as file:
    print('GRAPHIC DESIGNERS\n=================')
    for row in csv.DictReader(file):
        if row['Job Title'].strip() == 'Graphic Designer':
            print(f"{row['First Name'].strip()} {row['Last Name'].strip()},{row['Email'].strip()}")
