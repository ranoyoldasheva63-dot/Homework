#berilgan k soning n - darajasi 
# k = int(input("k"))
# n = int(input("n"))
# calucate = k**n
# print(calucate)



#Assignments operation
#campare

# = +=  -= *=  /= //= %=
# a = 9

# a = a + 2
# a **= 2


# a +=  1
# print(a)


#compare 
# > < >= <=  == True or false
# print(5 > 3)
# print(5 < 3)
# print(5 >= 5)
# print(5 == 5)
# print(5 != 7)



#ekranga ixtiyor son kiriting true chiqsin
# n = int(input("n:"))
# check = n > 0
# print(check)

# n = int(input("sonning kiriting"))
# k = n != 0
# print(k)

# n = int(input("Uch xonali son kirting"))
# onlik = n // 10 % 10
# check = onlik != 0

# print(check)

# 2 sonali son berilgan 
#M ; 23, 34, 56, 34 = 3 + 4 = 7 True, 56
#shu sonlarning raqamlari 
# yigindisi 5 dan katta bolsa 
#True ak holda False

# n = int(input("n:"))
# onlik = n // 10
# birlik = n % 10 // 10
# summa = onlik + birlik
# check = summa > 5
# print(check)


# 3 ta ogil  bolar bor 
# ali nodir sardor 3 tasida N somdan pul
# lola k som bor

# savol
# 3 ta bolaning summasi agar loladi summadan 
# 2 baravar katta bolsa true aks holda Fulse 
# n = int(input("n:"))
# ali = int(input("ali:"))
# nodir = int(input("nodir:"))
# sardor = int(input("sardor:"))
# lola = int(input("loal"))
# summa = ali + nodir + sardor
# katta = lola *2 > summa 
# print(katta)



# sanoq = 0
# def greet():
    # global sanoq
    # if sanoq < 10:
#         print("Hello World!")
#         sanoq += 1
#         great()
# greet()



def sumNum(n):

    if n > 0:
        return  n % 10sumNum(n //10)

        return 0

print(sumNum(78))
