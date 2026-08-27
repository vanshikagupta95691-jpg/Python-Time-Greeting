import time 
hour = int(time.strftime('%H'))
min = int (time.strftime('%M'))
print ("The current time is %H :%M")
if hour >=0 and hour<=12 :
   print("Good Morning ")
elif hour>=12 and hour<= 17:
    print("Good Afternoon")
elif hour>=17 and hour<= 19:
        print ("Good Evening")
else:
            print("Good night ")


