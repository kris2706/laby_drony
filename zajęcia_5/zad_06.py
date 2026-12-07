def suma_liczb(liczby):
    suma = 0
    for liczba in liczby:
        suma += liczba
    return suma

n = int(input())
lista_liczb = []

for _ in range(n):
    lista_liczb.append(int(input()))

wynik = suma_liczb(lista_liczb)
print(wynik)
