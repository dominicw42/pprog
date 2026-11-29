with open('healthy_lifestyle.txt', 'r', encoding='utf-8') as file:
    content = file.read()
with open('copy_healthy_lifestyle.txt', 'w', encoding='utf-8') as file:
    file.write(content)
