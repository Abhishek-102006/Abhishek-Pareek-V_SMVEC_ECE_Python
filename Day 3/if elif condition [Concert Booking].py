print("Welcome to the Concert Booking!!!")
print("\n Premium Seat = Rs18000 \n Diamond Seat = Rs10000 \n Platinum Seat = Rs7500 \n Gold Seat  = Rs5000 \n Silver Seat = Rs2000 \n Free Entry \n")

a = int(input("Enter the Amount:"))
if (a == 18000):
    print("Premium Seat Booked!!!")
elif (a == 10000):
    print("Diamond Seat Booked!!!")
elif (a == 7500):
    print("Platinum Seat Booked!!!")
elif (a == 5000):
    print("Gold Seat Booked!!!")
elif (a == 2500):
    print("Silver Seat Booked!!!")
else:
    print("Free Entry Booked!!!")
