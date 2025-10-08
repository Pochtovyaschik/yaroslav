def area(l, w):
    S = l * w
    return S

area1 = area(5, 3)
print(area1)

print("end 1")

def Can_Drink_Vodka(age):
    if age >= 18:
        return True
    else:
        return False
    
print("end 2")

if Can_Drink_Vodka(int(input())):
    print("Here's your vodka")
else:
    print("here's your apple juice")

print("end 3")

def Circle_Area(r):
    CircleS = 3.141521 * (r ** 2)
    return CircleS


def MoT(a, b, c):
    big = a
    if (a > b) and (a > c):
        return big
    else:
        big = b
    if (b > c) and (b > a):
        return big
    else:
        big = c
        return big

print(Circle_Area(int(input("Enter radius: "))))

a1 = int(input("Enter number #1: "))
b1 = int(input("Enter number #2: "))
c1 = int(input("Enter number #3: "))

print(MoT(a1, b1, c1))


