subjects = {
    "BCA": {
        1: ["C Programming", "Mathematics", "Digital Logic"],
        2: ["Python", "DBMS", "Web Technology"]
    },
    "MCA": {
        1: ["Python", "Statistics", "Cloud Computing","DSA","ADBMS","SEPM"],
        2: ["Java", "Data Structures", "Software Engineering"]
    }
}
 
programme = input("Enter programme (BCA/MCA): ").upper()
semester = int(input("Enter semester (1/2): "))
 
if programme in subjects and semester in subjects[programme]:
    print("Subjects:")
    for sem, subject_list in subjects[programme].items():
        if sem == semester:
            for subject in subject_list:
                print(subject)
else:
    print("Programme or semester not available.")
