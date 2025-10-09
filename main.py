line = "Terrible"

upper = True

new_line = ""

for char in line.lower():
    if upper:
        char=char.upper()

    new_line += char
    upper = not upper

print(new_line)


