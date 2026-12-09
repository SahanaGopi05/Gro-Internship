print("UNIT CONVERSIONS")
km = float(input("Enter Km value to be converted:"))
miles = km * 0.621371
cel = float(input("Enter the Celsius value to be converted: "))
far = (cel* (9/5))+32
kg = float(input("Enter the Kg value to be converted: "))
pou = kg * 2.20462
print(f"{km}km = {round(miles,2)}miles")
print(f"{cel}Celsius = {round(far,2)}Fahrenheit")
print(f"{kg}kg = {round(pou,2)}pounds")