import time
from decimal import Decimal, getcontext

getcontext().prec = 150
a = 0
b = 1
temp = 0
stop_val = int(input("Enter the number of terms in the Fibonacci series: "))
for i in range(stop_val):
    temp = a + b
    a = b
    b = temp
    if i % 20 == 0:    
        print(a)
        time.sleep(0.02)
        color = "\033[1;32;40m"
print("the golden ratio at this point is: ")
time.sleep(1)
print(Decimal(b)/Decimal(a))


