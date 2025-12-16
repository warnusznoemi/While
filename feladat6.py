import random

print("Ez a program 1 és 12 közötti véletlenszámokat generál, és csak a 3-mal oszthatóakat írja ki.")

szamok = [random.randint(1, 12) for _ in range(20)]
harommal_oszthato = [x for x in szamok if x % 3 == 0]

for szam in harommal_oszthato:
    print(szam)

print(f"Összesen {len(harommal_oszthato)} szám volt 3-mal osztható.")
