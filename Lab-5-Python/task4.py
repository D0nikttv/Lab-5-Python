import re
file = open('task_add.txt').read()
ban_list = ''
pattern_mail = r'\b[A-Za-z0-9-_]+@[A-Za-z0-9-_]+\.[a-z]{2,}'
find_mail = re.findall(pattern_mail, file)
pattern_date = r'[0-9]{1,4}+-[0-9]{1,4}+-[0-9]{1,4}+|[0-9]{1,4}+/[0-9]{1,4}+/[0-9]{1,4}+|[0-9]{1,4}+\.[0-9]{1,4}+\.[0-9]{1,4}+'
find_date = re.findall(pattern_date, file)
pattern_link = r'\w+://\w+'
find_link = re.findall(pattern_link, file)
print(find_link, len(find_link))
print(find_mail, len(find_mail))
print(find_date, len(find_date))