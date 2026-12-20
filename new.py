n = int(input())
n1 = set(map(int, input().split()))
target = n

for i in range(1, n + 2):
    if target not in n1:
        print(target)
        break  # Stops the loop immediately after printing once
    else:
        target = target - 1
