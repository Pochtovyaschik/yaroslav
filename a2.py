mat = int(input("math"))
minmat = 30
rus = int(input("rus"))
minrus = 40
inf = int(input("inf"))
mininf = 100

if (mat >= minmat and rus >= minrus or inf == mininf):\
    print("you pass")
else:
    print("GET OOOOOOOUTTTTTTTTTTTT")

print ("end 1")

print(((2+2))/(4*(3**2))+5)

print("end 2")

x = 1

print((2*(1/x))/(x**(2-x))+(1/4))

print("end 3")

age = int(input("your age: "))
name = str(input("your name: "))
fivecoins = int(input("how many rubles by five: "))
tencoins = int(input("how many rubles by ten: "))
hotdogamount = (((tencoins * 10) + (fivecoins * 5)) / 20)
if ((hotdogamount > 0) and(((age >= 21) and ((age % 2) == 0) and ((name != "Oleg") or (name != "oleg") or (name != "Олег") or (name != "олег"))) or ((name == "Inokentiy") or (name == "inokentiy") or (name == "Инокентий")or (name == "инокентий")))):
    print ("You can buy ", hotdogamount, "of our hotdogs")    
else:
    print("GET OOOOOOOUUUUUUUTTTTTTTTTTTTTTTTTTTTTT")

print("end 4")