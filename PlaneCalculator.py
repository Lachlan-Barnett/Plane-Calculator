# distance to melbourne is ~ 1750km
# hours is 2
# minutes is 3
# departure is 21:23

# ----------------- User Input -----------------
distance = int(input("Distance In km: "))
hours = int(input("Flight Hours: "))
minutes = int(input("Flight Minutes: "))
print()
departure = str(input("What Time Did You Depart (e.g. 18:45)? "))

# ----------------- Calculations -----------------
minBy60 = minutes / 60
duration = hours + minBy60
speed = distance / duration

# ----------------- Remove Semi Colon And Make It A List Of Strings -----------------
replace = departure.replace(':', ' ')
separate = replace.split()

# ----------------- Make It A List Of Ints -----------------
for x in range(len(separate)):
    separate[x] = int(separate[x])

# ----------------- Split The Hour And Minutes Into Separate Ints And Calculate -----------------
fHour = separate[0] + hours
fMin = separate[1] + minutes

# ----------------- Calculate 60 Minutes = 1 Hour -----------------
if fMin >= 60:
    fMin -= 60
    fHour += 1

# ----------------- Shift Back To 00 At Midnight -----------------
if fHour >= 24:
    fHour -= 24

# ----------------- Print Results -----------------
print()
print(f"Your speed is approximately: {speed:.2f} km/h")
print(f"Your flight duration is approximately: {duration:.2f} hrs")
print(f"You will arrive at approximately: {fHour:02d}:{fMin:02d}")