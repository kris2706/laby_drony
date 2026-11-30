n = int(input())
if n <= 0:
    print('błąd')
liczby = []
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
suma = 0
for t in liczby:
    suma += t
srednia = suma/len(liczby)
print(suma, srednia)