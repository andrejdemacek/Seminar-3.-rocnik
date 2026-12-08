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
    print(f"Ahoj, {pouzivatel}")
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
    print(f"Cau {priezvisko}!")

pozdrav(priezvisko = input("Zadaj priezvisko: "))

def pozdrav_1(priezvisko_1):
    return(f"Dobry den {priezvisko_1}!")

m1 = "Lackova"
m2 = "Dudik"
m3 = "Karkusova"
print(pozdrav_1(m1))
print(pozdrav_1(m2.upper()))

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
