n = int(input())
liczby = []
for i in range(n):
    liczby.append(int(input()))
max = liczby[0]
for t in liczby:
    if t > max:
        max = t
print('Największa= ', max)

