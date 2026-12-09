a = int(input("Enter the Accuracy of the AI Model [0-100]:"))
if (a > 90):
    print("Perfect AI Model")
elif (80 < a < 90):
    print("Good AI Model")
elif (64 <= a < 80):
    print("Average AI Model")
else:
    print("AI Model needs Improvement")
