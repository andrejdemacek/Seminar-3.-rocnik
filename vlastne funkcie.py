#1
def priemer(znamky):
    vysledok = sum(znamky) / len(znamky)
    return vysledok

ziak_1 = [1,2,4,2,5]
ziak_2 = [1,3,1,1,2,5]
ziak_3 = [1,2,4,1,5]
ziak_4 = [1,2,1,1,3,5]

print(f"Priemer znamok je: {priemer(ziak_1)}")
print(f"Priemer znamok je: {priemer(ziak_2)}")
print(f"Priemer znamok je: {priemer(ziak_3)}")
print(f"Priemer znamok je: {priemer(ziak_4)}")

#2
def vypis():
    print("  ********")
    print(" ***********")
    print("I love python")
    print(" ***********")
    print("  ********")
vypis()

#3
def pozdrav():
    print("Ahoj!")
    print("Ako sa mas?")
pozdrav()

#4
def nazov():
    pouzivatel = input("Ako sa volas: ")
    print(f"Ahoj, {pouzivatel}.")
nazov()

#5
def mat(a,b):
    s = a + b
    o = a - b
    n = a * b
    d = a / b
    print(s, o, n, d)
    return s,o,n,d
a =int(input("Zadaj prve cislo: "))
b =int(input("Zadaj druhe cislo: "))
mat(a, b)

#1.	Vytvor funkciu vitaj(), ktorá vypíše 3 ľubovoľné vety. Zavolaj ju dvakrát.
def vitaj():
    print("Cau!")
    print("Ako a mas?")
    print("Tak sa maj.")
vitaj()
vitaj()

#2.	Vytvor funkciu pozdrav(priezvisko), ktorá pozdraví používateľa podľa mena.
def pozdrav(priezvisko):
    return(f"Dobry den {priezvisko}!")

m1 = "Lackova"
m2 = "Dudik"
m3 = "Karkusova"
print(pozdrav(m1))
print(pozdrav(m2.upper()))

#3.	Vytvor funkciu sucin(a,b), ktorá vypíše súčin dvoch čísel.
def sucin(a,b):
    print(a*b)
sucin(5,10)

def nasob(a,b):
    return a * b
vysledok = nasob(3,5)
print(vysledok)
print(2 * vysledok)
print(vysledok + 10)

#4.	Vytvor funkciu obvod(a,b),ktorá vypočíta a vypíše obvod obdĺžnika
def obvod(c,d):
    print(2*(c+d))
obvod(2,8)

def ob(c , d):
    return 2*(c + d)
o1 = ob(10,15)
o2 = ob(20,30)
o3 = ob(30,40)
print(f"Obvod prveho obdlznika je: {o1}")
print(f"Obvod druheho obdlznika je: {o2}")
print(f"Obvod tretieho obdlznika je: {o3}")

if o1 > o2:
    print("Obvod o1 je vacsi ako o2.")
elif o1 < o2:
    print("Obvod o1 je mensi ako o2.")
else:
    print("Obvody su rovnake.")

#5.	Vytvor funkciu parnost (cislo), ktorá určí, či je číslo párne alebo nepárne.
def parnost(cislo):
    if cislo % 2 == 0:
        return("parne")
    else:
        return("neparne")
cislo = int(input("Zadaj cislo: "))
print(parnost(cislo))

#RETURN
#a
def sucet(a, b):
    return a + b

vysledok = sucet(4, 6) * 3
print(vysledok)

#b
def obsah(a, b):
    return a * b

obsah1 = obsah(4, 5)
obsah2 = obsah(3, 8)

if obsah1 > obsah2:
    print("Prvy obdlznik ma vacsi obsah.")
elif obsah2 > obsah1:
    print("Druhy obdlznik ma vacsi obsah.")
else:
    print("Oba obdlzniky maju rovnaky obsah.")

#c
def mocnina(cislo):
    return cislo ** 2

vysledok = mocnina(5) + 100
print(vysledok)

#d
def cena_po_zlave(cena, zlava):
    return cena * (1 - zlava / 100)

celkova_cena = cena_po_zlave(100, 20) + 3
print(celkova_cena)

#Funkcie + zoznam
#1
def najvyssia(zoznam):
    return max(zoznam)

teploty1 = [12, 15, 18, 20, 14]
teploty2 = [8, 10, 5, 12, 7]

print(najvyssia(teploty1))
print(najvyssia(teploty2))

#2
def cena_nakupu(zoznam):
    spolu = 0
    for polozka in zoznam:
        spolu += polozka
    return spolu

nakup1 = [2.50, 3.20, 1.80, 5]
nakup2 = [10, 2.50, 4.50]

print(cena_nakupu(nakup1))
print(cena_nakupu(nakup2))

#3
def priemer(zoznam):
    return sum(zoznam) / len(zoznam)

adam = [1, 2, 3, 1, 2]
eva = [2, 3, 4, 2, 1]

print(priemer(adam))
print(priemer(eva))

#4
def pocet_parnych(zoznam):
    pocet = 0
    for cislo in zoznam:
        if cislo % 2 == 0:
            pocet += 1
    return pocet

cisla1 = [1, 2, 3, 4, 5, 6]
cisla2 = [10, 15, 20, 25, 30]

print(pocet_parnych(cisla1))
print(pocet_parnych(cisla2))

#5
def jednotky(zoznam):
    pocet = 0
    for znamka in zoznam:
        if znamka == 1:
            pocet += 1
    return pocet

adam = [1, 2, 1, 3, 1]
eva = [2, 3, 1, 2, 4]

print(jednotky(adam))
print(jednotky(eva))

#6
def kladne(zoznam):
    vysledok = []
    for cislo in zoznam:
        if cislo > 0:
            vysledok.append(cislo)
    return vysledok

cisla1 = [-5, 3, 0, -2, 8, 10]
cisla2 = [4, -1, 7, -8, 0]

print(kladne(cisla1))
print(kladne(cisla2))

#7
def mocniny(zoznam):
    return [cislo ** 2 for cislo in zoznam]

cisla1 = [1, 2, 3, 4, 5]
cisla2 = [2, 4, 6, 8]

print(mocniny(cisla1))
print(mocniny(cisla2))

#8
def dlhe_slova(zoznam):
    return [slovo for slovo in zoznam if len(slovo) > 5]

ovocie = ["jablko", "hruska", "kiwi", "banan", "mandarinka"]
zvierata = ["pes", "macka", "slon", "krokodil", "zirafa"]

print(dlhe_slova(ovocie))
print(dlhe_slova(zvierata))

#9
def uspesni(zoznam, hranica):
    pocet = 0
    for bod in zoznam:
        if bod >= hranica:
            pocet += 1
    return pocet

body = [12, 18, 15, 8, 20, 17]
print(uspesni(body, 15))
print(uspesni(body, 10))
print(uspesni(body, 20))

#10
def delitelne(zoznam, cislo):
    return [x for x in zoznam if x % cislo == 0]

cisla = [2, 3, 5, 6, 10, 12, 15, 20]
print(delitelne(cisla, 2))
print(delitelne(cisla, 3))
print(delitelne(cisla, 5))