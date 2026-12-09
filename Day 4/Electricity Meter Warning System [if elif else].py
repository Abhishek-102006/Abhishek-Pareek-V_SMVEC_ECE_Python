print("Electricity Meter Warning System")

a = int(input("Enter the Electricity Consumption in units:"))
if (a < 100):
    print("Low Consumption")
elif (100 <= a <= 300):
    print("Normal Consumption")
elif (301 <= a <= 500):
    print("High Consumption")
else:
    print("Excessive Consumption")

    
