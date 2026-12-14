n = int(input())
liczby = []
indeks = 0

for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
    
najmniejsza = liczby[0]
if liczby [i] < najmniejsza:
    najmniejsza = liczby[i]
    indeks = i

print("Najmniejsza: ", najmniejsza)
print("Indeks", indeks)
