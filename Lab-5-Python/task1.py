import re
text = open('task1-en.txt').read()
pattern = '(([A-Za-z])+,)|(\[\S+\])'


End_list = []
for i in re.finditer(pattern, text):
    j = i.group()
    End_list.append(j)
print(End_list)

