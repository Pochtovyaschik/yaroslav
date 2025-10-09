with open("numbers.txt", "a", encoding="utf-8") as file:
    a = 0
    while (a<10):
        a = a + 1
        file.write(f"{str(a)} \n")

with open("numbers.txt", "r", encoding="utf-8") as file:
    numbers_file = file.readlines()

print(numbers_file)
temp = 0

with open("numbers.txt", "r", encoding="utf-8") as file:
    for i in numbers_file:
        temp = temp + int(i.strip())
        print(i.strip())
    print("sum: ", temp)
