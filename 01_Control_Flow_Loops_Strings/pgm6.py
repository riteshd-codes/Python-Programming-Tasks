attendance = ["Amit", "Neha", "Ravi", "XYZ", "Pooja"]
search_name = "XYZ"
found = False
 
for student in attendance:
    if student == "":
        continue
    if student == search_name:
        found = True
        break
 
if found:
    print(search_name, "is present.")
else:
    print(search_name, "is absent.")
