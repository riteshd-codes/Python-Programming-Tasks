count = int(input("Enter number of family members: "))
 
for i in range(count):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    print("Member", i + 1, ":", name, "-", age, "years")
 
print("Family details completed.")
