from datetime import datetime, timedelta
 
report_time = datetime.strptime(input("Enter reporting time (HH:MM): "), "%H:%M")
logout_time = datetime.strptime(input("Enter logout time (HH:MM): "), "%H:%M")
official_time = datetime.strptime("09:00", "%H:%M")
 
if report_time <= official_time:
    print("You reported on time.")
else:
    difference = report_time - official_time
    print("You are late by", difference)
 
if logout_time < report_time:
    logout_time = logout_time + timedelta(days=1)
 
working_time = logout_time - report_time
print("Total time spent:", working_time)
