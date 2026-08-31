c=input("Enter your city: ")
t=int(input("Enter the temperature: "))

if t>=30:
    print("It is hot outside")
elif 20<t<30:
    print("Great day to go outside")
else:
    print("It is cold outside")

import datetime
import calendar

n=datetime.datetime.now()
print("Current Time: ", n)
print(calendar.calendar(n.year))