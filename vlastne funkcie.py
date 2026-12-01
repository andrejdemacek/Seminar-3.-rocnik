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
