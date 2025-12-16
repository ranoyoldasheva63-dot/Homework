
m = int(input("n:"))
if m > 0:
    print(m+1)
else:
    print(m)
# 2
p = int(input("son yozing:"))
if p > 0 :
    print(p + 1)
else:
    print(p - 2)


# 3
son = int(input("son yozing:"))
k = ""
if son > 0:
    k = son + 1
elif son < 0:
    k = son - 2
else:
    k = 10
print(k)


# 4 , 5
son1 = int(input("son1:"))
son2 = int(input("son2:"))
son3 = int(input("son3:"))
musbat = 0
manfiy = 0

if son1 > 0:
    musbat += 1
elif son1 < 0:
    manfiy += 1
elif son2 > 0:
    musbat += 1
elif son2 < 0:
    manfiy += 1
elif son3 > 0:
    musbat += 1
elif son3 < 0:
    manfiy += 1
print("Musbat sonlar:", musbat)
print("Manfiy sonlar:", manfiy)


# 6
son1 = int(input("son1:"))
son2 = int(input("son2:"))
if son1 > son2:
    print(son1)
else:
    print(son2)


# 7
son1 = int(input("son1:"))
son2 = int(input("son2:"))
k = ""
if son1 > son2:
    k = 1
else:
    k = 2
print(k)

# 8

son1 = int(input("son1:"))
son2 = int(input("son2:"))
if son1 > son2:
    print(son1 ,son2 )
else:
    print(son2 ,son1)





# 9
A = int(input("A:"))
B = int(input("B:"))
p = ""
if A > B :
    p = B + A
else:
    p = B
print("B:",p)


a = int(input("A: "))
b = int(input("B: "))
if a > b:
    a, b = b, a
if a == b:
    a -= 1
print("A =", a)
print("B =", b)


# 10
a = int(input("A: "))
b = int(input("B: "))
if a != b:
    yigindi = a + b
    a = yigindi
    b = yigindi
else:
    a = 0
    b = 0
print("A =", a)
print("B =", b)
