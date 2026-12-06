from datetime import date
 
day = int(input("Enter birth day: "))
month = int(input("Enter birth month: "))
year = int(input("Enter birth year: "))
 
dob = date(year, month, day)
today = date.today()
 
age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age = age - 1
 
print("Your age:", age, "years")
 
if age >= 18:
    print("Eligible for voting.")
else:
    print("Not eligible for voting.")
 
retirement_ages = {
    "State Government": 58,
    "Teaching": 60,
    "Vice Principal": 65,
    "Vice Chancellor": 70
}
 
for job, limit in retirement_ages.items():
    if age < limit:
        print(job + ": Below retirement age.")
    else:
        print(job + ": Retirement age reached.")
