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
