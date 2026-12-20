import time
r = 1
n= 2
for i in range(10000000):
    equat = r*n
    print(equat)
    time.sleep(0.02)
    r+=1
    n+=r