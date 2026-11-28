job_title = 'Software Engineer'
with open('it_company.csv', 'r', encoding='utf-8') as file:
    counter = 1
    for line in file:
        if job_title in line:
            print(f'{counter}. {line}', end='')
            counter += 1
