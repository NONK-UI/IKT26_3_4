from random import *

ostud = ["piim", "sai", "õunad", "juust"]
hinnad = []

for i in range(len(ostud)):
    hind = round(uniform(0.5, 3), 2)
    hinnad.append(hind)

print("Tere tulemast ostunimekirja programmi")
print("Meil on:", ostud)
print("Hinnad on", hinnad)

for i in range(len(ostud)):
    print(f"{ostud[i]} - {hinnad[i]} €")

ostukorv = []

for ost in ostud:
    vastus = input(f"Kas soovid osta {ost}? (jah/ei): ")
    if vastus.lower() == "jah":
        while True:
            kogus = input(f"Kui palju {ost} soovid osta? ")
            if kogus.isdigit():
                kogus = int(kogus)
                summa = kogus * hinnad[ostud.index(ost)]
                ostukorv.append((ost, kogus, hinnad[ostud.index(ost)], summa))
                break
            else:
                print("Vale sisend! Palun sisesta täisarv.")

kokku = 0
for ost in ostukorv:
    kokku += ost[3] 

print("Tšekk:")
for ost in ostukorv:
    print(f"{ost[0]} - {ost[1]} tk - {ost[2]} € - {ost[3]} €")

print(f"Kokku: {kokku} €")

















ül 3 
from random import *


nädalapäevad = ["Esmaspäev", "Teisipäev", "Kolmapäev", "Neljapäev", "Reede", "Lauapäev", "Pühapäev"]

while True:
    päev = input("Sisesta nädalapäev number (1-7): ")
    if päev.isdigit():
        päev = int(päev)
        if 1 <= päev <= 7:
            print("Nädalapäev:", nädalapäevad[päev - 1])
            break
        else:
           print("vale number")
    else:
        print("Vale Sisend")


ül4 



arvud = []
for i in range(5):
    while True:
        arv = input(f"sisesta {i+1}. arv: ")
        try: 
            arv = float(arv)
            arvud.append(arv)
            break 
        except ValueError:
            print("Vale sisend")
    print("sisesta arvud:", arvud)
    print("Tagurpidi:", arvud[::-1])
    print("Kasvavalt:", sorted(arvud))
    print("Kaha

    ül5

          import random

arvud = []
paarus = []
paaritu = []

for i in range(10):
    arvud.append(random.randint(1, 100))

for arv in arvud:
    if arv % 2 == 0:
        paarus.append(arv)
    else:
        paaritu.append(arv)
print("Paarisarvud:", paarus, "Pikkus:", len(paarus))
print("Paaritud arvud:", paaritu, "Pikkus:", len(paaritu))

