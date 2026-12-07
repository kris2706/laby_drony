def przywitaj(imie):
    return f"Cześć! {imie}"
for i in range(2):
    imie = input()
    powitanie = przywitaj(imie)
    print(powitanie)