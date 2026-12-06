# File 2: mainf.py
import area
 
acres = float(input("Enter land area in acres: "))
gunthas = area.convert_to_gunthas(acres)
 
print("Land area:", acres, "acre(s)")
print("Land area:", gunthas, "gunthas")
