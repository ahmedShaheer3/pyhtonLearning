device_status = "active"
temperature = 22  # Current temperature in Celsius
if device_status== "active":
    if temperature > 35:
        print("Heating is ON")
    else :
        print("Cooling is ON")

else :
    print("Device is offline")