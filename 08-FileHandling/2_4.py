job_title = 'Software Engineer'
with open('it_company.csv', 'r', encoding='utf-8') as src, open('software_engineer.txt', 'w', encoding='utf-8') as dst:
    for line in src:
        if job_title in line:
            dst.write(line)
