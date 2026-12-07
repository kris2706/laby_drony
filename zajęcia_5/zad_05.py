def czy_parzysta(liczba):
    if liczba % 2 == 0:
        return True
    else:
        return False
liczba = int(input())
wynik = czy_parzysta(liczba)
print (wynik)    