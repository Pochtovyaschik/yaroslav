file = open("test.txt", "r", encoding="utf-8")
content = file.read()
file.close()
print(content)

with open("test.txt", "r", encoding="utf-8") as file:
    content = file.read()
print(content)

# formats "r" - read(default)\ "w" - write; rewrites file, creates one if lacks\ "a" - add; adds in the end of the file\ "r+" - reads and writes
with open("yabloko.txt", "w", encoding="utf-8") as file:
    file.write("alpe.gif jhksdrfgawrlifghulilrawe \n")
    file.write("banaan.gif nhfweuifbhwehfwe \n")

with open("yabloko.txt", "a", encoding="utf-8") as file:
    file.write("ipomstor fbhdasasfbhlabfaaaaaaaaaaaaaaaaaa")

# reading methods

with open("yabloko.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print("File: ")
    print(content)

with open("yabloko.txt", "r", encoding="utf-8") as file:
    line1 = file.readline()
    line2 = file.readline()
    print("First line: ", line1)
    print("second line: ", line2)

with open("yabloko.txt", "r", encoding="utf-8") as file:
    idk = file.readlines()
    print("all lines as list: ")
    for i in idk:
        print(i.strip()) #strip removes spaces and enters


                