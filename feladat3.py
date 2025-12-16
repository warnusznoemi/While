print("Ez a program kiírja a páratlan számokat csökkenő sorrendben 10-től 1-ig:")
for szam in range(10, 0, -1):
    if szam % 2 != 0:
        print(szam)
