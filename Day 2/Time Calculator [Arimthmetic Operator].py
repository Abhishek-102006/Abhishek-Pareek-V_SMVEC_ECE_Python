print("Time Calculator [Seconds to Hours Conversion]")

Total_seconds = 7356
Hours = Total_seconds // 3600
Remaining_Seconds = Total_seconds % 3600
Minutes = Remaining_Seconds//60
Seconds = Remaining_Seconds%60

print("Hours:", Hours)
print("Minutes:", Minutes)
print("Seconds:", Seconds)
