while True:
    szam = int(input("Kérem, adjon meg egy páros számot: "))
    if szam % 2 == 0:
        print(f"Köszönöm! A megadott szám páros: {szam}")
        break
    else:
        print("Ez nem páros szám, próbálja újra!")
