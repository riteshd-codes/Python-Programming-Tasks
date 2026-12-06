def centigrade_to_fahrenheit(c):
    return (c * 9 / 5) + 32
 
def fahrenheit_to_centigrade(f):
    return (f - 32) * 5 / 9
 
c = float(input("Enter temperature in Centigrade: "))
print("Fahrenheit:", centigrade_to_fahrenheit(c))
 
f = float(input("Enter temperature in Fahrenheit: "))
print("Centigrade:", round(fahrenheit_to_centigrade(f), 2))
