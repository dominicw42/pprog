import re
with open('report.txt', 'r', encoding='utf-8') as file:
    email = file.read()
amounts = re.findall(r'€(\d+(?:\.\d+)?)', email)
total = sum(float(a) for a in amounts)
print('Amounts:', amounts)
print('Total spent:', total)
