pizza = int(input("Ile kawalkow pizzy jest w pudelku?"))

liczbaosob = int(input("Ile osob ja je?"))

kawalki = pizza // liczbaosob
reszta = pizza % liczbaosob

print("Jedna osoba zje", kawalki, "kawałków")
print("Zostanie", reszta, "kawałków pizzy, kto pierwszy ten lepszy!")
