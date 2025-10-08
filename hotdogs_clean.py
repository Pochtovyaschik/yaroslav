# Separated program from the lesson
age = int(input("your age: "))
name = str(input("your name: "))
fivecoins = int(input("how many rubles by five: "))
tencoins = int(input("how many rubles by ten: "))
hotdogamount = (((tencoins * 10) + (fivecoins * 5)) / 20)
if ((hotdogamount > 0) and(((age >= 21) and ((age % 2) == 0) and ((name != "Oleg") or (name != "oleg") or (name != "Олег") or (name != "олег"))) or ((name == "Inokentiy") or (name == "inokentiy") or (name == "Инокентий")or (name == "инокентий")))):
    print ("You can buy ", hotdogamount, "of our hotdogs")    
else:
    print("GET OOOOOOOUUUUUUUTTTTTTTTTTTTTTTTTTTTTT")
print ("end of the program", age, name, fivecoins, tencoins, hotdogamount)
print ("variables: ", age, name, fivecoins, tencoins, hotdogamount)