n = int(input())
liczby_1 = []
if n <= 0:
    print('błąd')
for i in range(n):
    liczby_1.append(int(input()))
liczby_dodatnie = []
for t in liczby_1:
    if t > 0:
        liczby_dodatnie.append(t)
print(liczby_dodatnie)
print(len(liczby_dodatnie))