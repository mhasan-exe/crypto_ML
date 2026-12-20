t = int(input())
for i in range(t):
    n = int(input())
    s = input()
    if s[i] != s[i+1]:
        for j in range(i+1, n-1):
            if s[j] == s[j+1]:
                break
        s = s[:i+1] + s[i+2:]
    else:
        pass
    print(n-len(s))
