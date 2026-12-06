lot = "A"
slot = int(input("Enter parking slot number: "))
 
if slot >= 35 and slot <= 49:
    print("Welcome to", lot, "and your parking number is", slot)
else:
    print("Parking full, go to next lot")
