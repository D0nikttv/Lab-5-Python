import re
f2 = open('task2.html', errors='ignore').read()
r3 = r'#[0-9A-Fa-f]{6}'
match3 = re.findall(r3,f2)
print(match3)
