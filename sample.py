import time
y = int(input("5 digit code: "))
b = 00000
i = 0
while b <=y:
    b+=1
    i+=1
    if i%50 == 0:
        print(i , "attempts reached!")
        time.sleep(0.02)
print(f"Your key was {b}")