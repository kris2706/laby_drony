n = int(input())
wyniki = []
wynik = int(input())
for i in range(n):
    if wynik >= 0 and wynik <= 100:
        wyniki.append(wynik)
        wynik = int(input())
    else:
        print("Niepoprawny wynik")
        wynik = int(input())
p = int(input())
for wynik in wyniki:
    if wynik < p:
        suma += wynik
print("Wyniki: ", wyniki)
print("Poniżej progu: ", )


    
    
