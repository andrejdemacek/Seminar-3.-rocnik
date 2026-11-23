znamky = [1, 2, 3, 4, 5]
print(znamky[2])

ovocie = ['banan', 'jablko', 'mango', 'kaki', 'ananas']
print(ovocie[3])
print(ovocie[-2])
print(ovocie[1:4])

# 1) Vytvor zoznam cisla, ktorý bude obsahovať hodnoty 5, 10, 15, 20, 25. Vypíš celý zoznam, jeho prvý ,posledný a predposledný prvok.
cisla = [5, 10, 15, 20 ,25]
n = 0
print(cisla)
while n >= -2:
    print(cisla[n])
    n -= 1

# 2) Máme zoznam: farby = ["cervena", "modra", "zelena"] Zmeň druhý prvok na "zlta" a vypíš upravený zoznam.
farby = ["cervena", "modra", "zelena"]
farby.pop(1)
farby.insert(1,"zlta")
print(farby)

# 3) Vytvor zoznam mena s tromi menami. Pridaj štvrté meno pomocou append(), odstráň jedno meno pomocou remove() a vypíš počet zostávajúcich prvkov.
mena = ['Mikulas', 'Frederik', 'Dalibor']
mena.append(input('Zadaj meno: '))
mena.remove('Mikulas')
print(f'Pocet prvkov: {len(mena)}')

from random import randint
mena = ['Mikulas', 'Frederik', 'Dalibor']
mena.append(input('Zadaj meno: '))
mena.pop(randint(0, len(mena) - 1))
print(f'Pocet prvkov: {len(mena)}')
print(mena)

cisla = [12 ,725 ,3 ,25 ,95 ,31]
for i in cisla:
    print(i)
print()
for z in range(len(cisla)):
    print(cisla[z])
print()
h = 0
while h < len(cisla):
    print(cisla[h])
    h += 1
print()

znamky = []
for i in range(5):
    znamka = int(input("Znamka: "))
    znamky.append(znamka)
print("Znamky su: ",znamky)
print("Priemer je: ", sum(znamky) / len(znamky))

z = [int(input("Znamka: ")) for i in range(5)]
print(z)

#Úloha 1) Vytvor zoznam cisla = [3, 6, 9, 12, 15] a pomocou cyklu for vypíš všetky jeho prvky, každý na samostatný riadok.
cisla = [3, 6, 9, 12, 15]
for i in cisla:
    print(i)

#Úloha 2) Vytvor zoznam mena = ["Adam", "Eva", "Peter", "Jana"] a pomocou cyklu while vypíš všetky mená.
mena = ["Adam", "Eva", "Peter", "Jana"]
i = 0
while i < len(mena):
    print(mena[i])
    i += 1

#Úloha 3) Máš zoznam cisla = [4, 8, 12, 16, 20]. Pomocou cyklu for vypočítaj súčet všetkých čísel. Nepoužívaj funkciu sum().
cisla = [4, 8, 12, 16, 20]
sucet = 0
for i in cisla:
    sucet += i
print(sucet)

#Úloha 4) Máš zoznam cisla = [3, 8, 11, 14, 17, 20]. Pomocou cyklu for a podmienky if vypíš iba párne čísla.
cisla = [3, 8, 11, 14, 17, 20]
parne = [x for x in cisla if x % 2 == 0]
print (parne)

#1
nakup = []
for i in range(5):
    vec = input("Zadaj produkt: ")
    nakup.append(vec)
print(f"Nakupny zoznam: {nakup}")
print(f"Pocet produktov je: {len(nakup)}")

#2
teploty = []
for i in range(5):
    teplota = float(input("Zadaj teplotu: "))
    teploty.append(teplota)
print(f"Zoznam teplot je: {teploty}")
print(f"Najvysia teplota bola: {max(teploty)}")
print(f"Najnizsia teplota bola: {min(teploty)}")
print(f"Priemer teplot je: {sum(teploty) / len(teploty)}")

#3
body = []
for i in range(6):
    ziak = int(input("Zadaj body ziaka: "))
    body.append(ziak)
print(f"Body: {body}")
print(f"Priemer bodov je: {sum(body) / len(body)}")
aspon_15 = 0
ziak_s = "ziak"
for j in body:
    if j >= 15:
        aspon_15 += 1
print(f"Pocet ziakov s aspon 15 bodmi: {aspon_15}")

#4
cisla = [i for i in range(1, 21)]
print(cisla)

#5
mocniny = [i ** 2 for i in range(1, 11)]
print(mocniny)

#6
delitelne_piatimi = [i for i in range(1, 51) if i % 5 == 0]
print(delitelne_piatimi)

#7
znamky = [int(input(f"Zadaj znamku: ")) for i in range(5)]
priemer = sum(znamky) / len(znamky)

print("Znamky:", znamky)
print("Priemer:", priemer)