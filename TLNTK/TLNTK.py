import math #kustutasin * from 
#lisasin sisenditele float(input(...)), et arvutada arvudega. parandasin jutumärkide ja sulude vead, lisasin puuduvad tähed. lisasin t diagonaali arvutamise oli sqr ja lõppus pidi olema t.
print("Ruudu karakteristikud")
a = float(input("Sisesta ruudu külje pikkus => ")) 
S = a ** 2                           
print("Ruudu pindala", S)
P = 4 * a
print("Ruudu ümbermõõt", P)
di = a * math.sqrt(2)
print("Ruudu diagonaal", round(di, 2))

print()
print("Ristküliku karakteristikud")
b = float(input("Sisesta ristküliku 1. külje pikkus => "))
c = float(input("Sisesta ristküliku 2. külje pikkus => "))
S = b * c
print("Ristküliku pindala", S)
P = 2 * (b + c)
print("Ristküliku ümbermõõt", P)
di = math.sqrt(b**2 + c**2)
print("Ristküliku diagonaal", round(di))

print()
print("Ringi karakteristikud")
r = float(input("Sisesta ringi raadiuse pikkus => "))
d = 2 * r
print("Ringi läbimõõt", d)
S = math.pi * r**2
print("Ringi pindala", round(S))
C = 2 * math.pi * r
print("Ringjoone pikkus", round(C))