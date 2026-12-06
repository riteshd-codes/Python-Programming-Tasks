cities = ["Pune", "Mumbai", "Nashik"]
total = 0
 
for city in cities:
    aqi = int(input("Enter AQI of " + city + ": "))
    total = total + aqi
    print(city, "AQI:", aqi)
 
average = total / len(cities)
print("Average AQI:", round(average, 2))
