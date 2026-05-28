print("Podaj dwie liczby przystojniaku i znak działania")
liczba1 = int(input("Podaj liczbę pierwszą"))
liczba2 = int(input("Podaj liczbę drugą"))
znak = input("Podaj znak: \n+,-,*,/")
wynik = 0
if znak == "+":
    wynik= liczba1+liczba2

elif znak == "-":
    wynik= liczba1-liczba2

elif znak == "*":
    wynik= liczba1*liczba2

elif znak == "/":
    wynik= liczba1/liczba2

print("Twój wynik to", wynik)