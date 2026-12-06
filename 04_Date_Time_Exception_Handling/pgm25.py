from datetime import date
 
birth_date = date(2005, 10, 26)
today = date.today()
 
this_year_birthday = date(today.year, birth_date.month, birth_date.day)
 
if this_year_birthday < today:
    next_birthday = date(today.year + 1, birth_date.month, birth_date.day)
else:
    next_birthday = this_year_birthday
 
print("Date of birth:", birth_date)
print("Next birthday:", next_birthday)
print("Days remaining:", (next_birthday - today).days)
