import re 
import csv
with open('task3.txt') as file:
    FileName = 'users.csv'

    file = file.read()

    pattern_ID = r'\s\d{1,3}\b'
    pattern_mail = r'\b\S+@\S+\.\w+\b'
    pattern_date = r'\b\d+-\d+-\d+\b'
    pattern_name = r'\b[A-Z][a-z]+\b'
    pattern_link = r'\b\w+://\S+\b'

    mail_list = re.findall(pattern_mail, file)
    date_list = re.findall(pattern_date, file)
    name_list = re.findall(pattern_name, file)
    link_list = re.findall(pattern_link, file)
    ID_list = re.findall(pattern_ID, file)

    with open(FileName, 'w', newline='') as f:
        writer = csv.writer(f)
        for i in range(0,250):
            row = [ID_list[i], name_list[i], mail_list[i], date_list[i], link_list[i]]
            writer.writerow(row)
    
    with open(FileName, 'r', newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            print('; '.join(row))



