szoveg = input("Kérem, adja meg a kiírandó szöveget: ")
alkalom = int(input("Hányszor szeretné kiírni a szöveget? "))

for i in range(alkalom):
    print(f"{i+1}. alkalom: {szoveg}")
