def terms():
    answer = input("Do you accept the terms and conditions? (yes/no): ")
    if answer.lower() == "yes":
        print("Terms accepted.")
    else:
        print("Terms not accepted.")
 
users = int(input("Enter number of users: "))
 
for i in range(users):
    print("User", i + 1)
    terms()
