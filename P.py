L = int(input("enter wanted length needed for fibonacci: "))
a, b = 0, 1
for i in range(L):
    print(a, end=' ')
    a, b = b, a + b
print()