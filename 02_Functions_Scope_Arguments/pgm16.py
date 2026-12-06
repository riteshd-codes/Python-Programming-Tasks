def vehicle_average(distance, litres):
    if litres == 0:
        return -1
    return distance / litres
 
distance = float(input("Enter distance travelled (km): "))
litres = float(input("Enter fuel used (litres): "))
 
average = vehicle_average(distance, litres)
 
if average == -1:
    print("Error: Fuel used cannot be zero.")
else:
    print("Vehicle average:", round(average, 2), "km/litre")
