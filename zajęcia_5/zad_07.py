def dodatnie(liczby):
    wynik = []
    for liczba in liczby:
        if liczba > 0:
            wynik.append(liczba)
    return wynik

n = int(input())
oryginalna_lista = []

for _ in range(n):
    oryginalna_lista.append(int(input()))

nowa_lista = dodatnie(oryginalna_lista)

print(oryginalna_lista)
print(nowa_lista)
