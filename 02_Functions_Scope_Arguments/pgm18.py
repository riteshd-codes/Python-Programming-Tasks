def calculate_fare(distance):
    return distance * 12
 
def calculate_tip(fare):
    return fare * 0.10
 
fare_function = calculate_fare
 
distance = float(input("Enter trip distance in km: "))
fare = fare_function(distance)
tip = calculate_tip(fare)
 
print("Trip fare: Rs.", fare)
print("Driver tip: Rs.", tip)
print("Total amount: Rs.", fare + tip)
