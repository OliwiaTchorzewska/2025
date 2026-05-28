import random
from operator import truediv

cyferka = random.randint(1,100)
innaliczba = True
print("Siemka!Będziemy zgadywać liczbę")
iloscprob = 0
while innaliczba:
    iloscprob = iloscprob + 1
    liczbauzytkowanika = int(input())
    if liczbauzytkowanika<cyferka:
        print("Za mała!")
    elif liczbauzytkowanika>cyferka:
        print("Za duża!")
    else:
        innaliczba = False

print("Ilosc prob to", iloscprob)
print("Brawo byku")
