print("your mission is to rob a bank")
age = int(input("Guard 1: what's your age??? "))
if ((age % 3 == 0) or (age >= 40)):
    print("you pass")
else:
    print("go away kid!")
    exit()
name = str(input("Guard 2: what's your name? "))
if ((name != "Oleg") and (len(name) >= 4)):
    print("you pass")
else:
    print("go away!")
    exit()
tencoins = int(input("Guard 3: How many 10 coins you have? "))
fivecoins = int(input("Guard 3: And 5 coins??? "))
tencoins = tencoins * 10
fivecoins = fivecoins * 5
if (((tencoins + fivecoins) % 7 == 0) or ((tencoins ** 2) + (fivecoins ** 2) > 500)):
    print("you pass")
else:
    print("go away!")
    exit()
safeunlocked = False
print("now you need to hack the safe! Use 0-9 numbers")
while(safeunlocked == False):
    code = input("try to pick a code: ")
    codelist = map(int, list(code))
    codesum = sum(codelist)
    codeeven = 0
    codeodd = 0
    for i in range(0, len(code)):
        if (i % 2 == 0):
            codeeven += 1
        elif (i % 2 == 1):
            codeodd += 1
    if ((not ("5" in code) and ("3" in code)) and (codesum == 2 or (codesum - 1) % 2 == 0) and (((len(code) % 2 == 0) and (codeeven == codeodd)) or ((len(code) % 2 == 1) and (codeeven - codeodd == 1)))):
       safeunlocked = True
    else:
        print("Try again!")
        codesum = 0
print ("Unlocked :DDDD")