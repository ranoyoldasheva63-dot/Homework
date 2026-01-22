# Bankomd

# password = ()
# parol = input("Plastik kartangiz parolini kiriting:")
# print(("Parol qabul qilindi"))

# bosh_menu = ()
# print("---Bosh Menyu---")
# print("1.Balansni tekshirish")
# print("2.Naqd pul olish")
# print("3.MSM xabr ulash")
# print("4.Parolni o'zgartirish")
# print("5.Mobil aloqa uchun to'lov")
# print("6.kredit to'lovlari")
# print("7.Komunal to'lovlar")
# print("8.dasturdan chiqish")

# tanlov = input("Tanlovingiz (1-8):")

# if tanlov == "1":
#     balansni_tekshirish = () 
#     print("balasingizda 1250000 so'm mablag bor.")
#     input("Orqaga qaytish uchun enter bosing...")
# elif tanlov == "2":
#     print("Naqd pul olish")

#     print("1.50ming")
#     print("2.100ming")
#     print("3.150ming")
#     print("4.200ming")
#     print("5.300ming")
#     print("6.400ming")
#     print("5.Boshqa summa")

#     summa = input("tanlov:")
#     print("pul berilmoqda...")
# elif tanlov =="3":
#     print("1.SMS xabarni o'chirish")
#     print("2.SMS xanarni yoqish")
#     sms = input("tanlov:")
#     print("Sozlama o'zgartiriladi")
# elif tanlov =="4":
#     yangi = input("yangi parolni kiriting:")
#     print("Sozlama o'zgartirildi")
# elif tanlov =="5":
#     print("Mobil aloqa uchun to'lov:")
#     print("1.Uzmobile")
#     print("2.Beeline")
#     print("3.Ucell")
#     print("4.UMS")
#     print("5.Perfectum")
    
#     operator = input("Tanlov:")
#     print("To'lov amalga oshirildi")
# elif tanlov =="6":
#     kredit = input("Kredit raqamni kiriting:")
#     print("To'lov amalga oshirildi")
# elif tanlov =="7":
#     print("Komunal to'lovlar:")
#     print("1.Elektr energiyasi")
#     print("2.gaz")
#     print("3.suv")
#     komunal = input("Tanlov:")
#     print("Tolov amalga oshirildi")
# elif tanlov =="8":
#     print("daturdan chiqildi. Xayri!")


#
# Ism Familya PDP unversity all

# R 
# for row in range(7):
#     for col in range(5):
#         if col == 0 or (col == 4 and (row != 0 and row != 3)) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()
    


# # A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # N
# for row in range(6):
#     for col in range (6):
#         if col==0 or col==5 or (row== col and (col>0 and col<5)):
#             print("*",end="")
#         else:
#             print(end="")
#     print()


# # O
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and (row != 0 and row != 6)) or ((row == 0 or row == 6) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()




# # Y
# for row in range(5):
#     for col in range(5):
#         if (col == 2 and row > 1) or (row == col and col < 2) or (row == 0 and col == 4) or (row == 1 and col == 3):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # L
# for row in range(5):
#     for col in range(5):
#         if col == 0 or (row == 4 and col < 4):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# # D
# for row in range(7):
#     for col in range(5):
#         if (col == 0) or (col == 4 and row != 0 and row != 6) or ((row == 0 or row == 6) and col > 0 and col < 4):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# # A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# # S
# for row in range(7):
#     for col in range(5):
#         if (row == 0 and col > 0 and col < 4) or \
#            (row == 3 and col > 0 and col < 4) or \
#            (row == 6 and col > 0 and col < 4) or \
#            (col == 0 and 0 < row < 3) or \
#            (col == 4 and 3 < row < 6):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()




# # h
# for row in range(7):
#     for col in range(5):
#         if col == 0 or col == 4 or (row == 3 and 0 < col < 4):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# for row in range(7):
#     for col in range(5):
#         if col == 0 or (row == 0 and col < 5) or (row == 3 and col < 5) or (row == 6 and col < 5):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# # v
# n = 4  # qatorda soni
# m = 7  # ustunda soni
# i, j = 0, m - 1

# for row in range(n):
#     for col in range(m):
#         if row == col or (row == i and col == j):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     i += 1
#     j -= 1
#     print()




# #  A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()





# # 3
# #  A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# # N
# for row in range(6):
#     for col in range (6):
#         if col==0 or col==5 or (row== col and (col>0 and col<5)):
#             print("*",end="")
#         else:
#             print(end="")
#     print()





# # v
# n = 4  # qatorda soni
# m = 7  # ustunda soni
# i, j = 0, m - 1

# for row in range(n):
#     for col in range(m):
#         if row == col or (row == i and col == j):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     i += 1
#     j -= 1
#     print()


# #A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# #Q
# for row in range(7):
#     for col in range(5):
#         #  harfi asosiy to'rtburchagi
#         if ((row == 0 or row == 6) and 0 < col < 4) or \
#            ((col == 0 or col == 4) and 0 < row < 6):
#             print("*", end="")
#         # Q harfiga qo'shimcha diagonal
#         elif row == col and row > 2:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# #i
# for row in range(7):
#     for col in range(5):
#         if row == 0 or row == 6 or col == 2:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()




# # z
# for row in range(7):
#     for col in range(5):
#         if row == 0 or row == 6 or col == 4 - row:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# List and tuple

#1
# fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# del fruits[3]   
# del fruits[1]   

# print(fruits)

# #2
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# numbers = [x for x in numbers if x % 2 != 0]

# print(numbers)


# #3
# my_list = [10, 20, 30, 40, 50, 60, 70, 80]

# del my_list[3:6]

# print(my_list)


# #4
# cities = ["New York", "London", "Tokyo", "Moscow", "Paris"]

# del cities[2]

# print(cities)



# #5
# numbers = [5, 10, 15, 20, 25]

# del numbers[0]
# del numbers[-1]

# print(numbers)



# #6
# fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# fruits = [fruits[1]]

# print(fruits)



# #7
# items = [1, 2, 3, 4, 5]

# items.clear()

# print(items)


# #8
# cars = ["Toyota", "Ford", "BMW", "Audi"]

# element = cars.pop(1)
# cars.append(element)

# print(cars)




# #9
# numbers = [1, 2, 3, 4, 5]

# numbers.reverse()

# print(numbers)



# #tupleee
# #1
# fruits = ('apple', 'banana', 'cherry', 'orange', 'kiwi')


# print("Birinchi element:", fruits[0])
# print("Oxirgi element:", fruits[-1])

# print("Uchinchi element:", fruits[2])


# #2
# numbers = (1, 2, 3, 4, 2, 5, 6, 2)

# print("2 soni soni:", numbers.count(2))

# print("5 soni indeksi:", numbers.index(5))

# #3
# colors = ('red', 'green', 'blue')

# color_list = list(colors)

# color_list.append('yellow')

# colors = tuple(color_list)

# print(colors)


# #4
# letters = ('a', 'b', 'c', 'd', 'e')

# reversed_letters = letters[::-1]

# print(reversed_letters)


# #5
# nested_tuple = (1, 2, (3, 4, 5), 6, 7)

# print("Ichki tuple ikkinchi elementi:", nested_tuple[2][1])

# for element in nested_tuple:
#     print(element)


# #6
# my_tuple = (10, 20, 30, 40, 50)

# my_list = list(my_tuple)

# my_list.append(60)

# my_tuple = tuple(my_list)
# print(my_tuple)

# #7
# tuple1 = (1, 2, 3)
# tuple2 = (4, 5, 6)

# new_tuple = tuple1 + tuple2

# print(new_tuple)





# #list va tuple 
# #1
# numbers = [10, 20, 30, 40, 50]
# numbers[0] = 100

# numbers.append(60)

# print("List:", numbers)
# print("Uzunligi:", len(numbers))



# #2
# fruits = ['apple', 'banana', 'cherry']

# fruits.append('orange')
# fruits.append('kiwi')

# fruits[fruits.index('banana')] = 'mango'

# fruits.sort()

# print(fruits)

# #3
# students = ['Ali', 'Olim', 'Zarina', 'Jasur', 'Sabina']
# print("Zarina indeksi:", students.index('Zarina'))

# print("Birinchi:", students[0])
# print("Oxirgi:", students[-1])


# #4
# my_tuple = (5, 10, 15, 20, 25)

# print("Uchinchi element:", my_tuple[2])

# print("Elementlar soni:", len(my_tuple))

# #5
# my_tuple = (1, 2, 3)
# my_list = [1, 2, 3]

# my_list.append(4)
# print("List:", my_list)

# #6
# colors = ('red', 'green', 'blue')

# color_list = list(colors)

# color_list.append('yellow')
# colors = tuple(color_list)

# print(colors)


# #with list 7
# colors = ('red', 'green', 'blue')

# color_list = list(colors)

# color_list.append('yellow')
# colors = tuple(color_list)

# print(colors)


# #with tuple 7
# my_tuple = (10, 20, 30, 40)

# reversed_tuple = my_tuple[::-1]

# print(reversed_tuple)


# #8
# num_list = [10, 20, 30, 40]
# num_tuple = (50, 60, 70, 80)

# new_list = num_list + list(num_tuple)

# print("Yangi ro‘yxat:", new_list)

# print("Eng kichik qiymat:", min(new_list))
# print("Eng katta qiymat:", max(new_list))


# #9
# nested_tuple = (1, 2, (3, 4, 5), 6, 7)

# print("Ichki tuple elementlari:")
# for item in nested_tuple[2]:
#     print(item)

# print("Barcha elementlar:")
# for element in nested_tuple:
#     print(element)

# #10
# numbers = [2, 4, 6, 8, 10]

# new_numbers = [x * 2 for x in numbers]

# print(new_numbers)


# #11
# my_list = ['apple', 'banana', 'cherry', 'date', 'fig']

# my_list.remove('cherry')

# my_list.pop()

# print(my_list)

# #12
# ages = [34, 23, 45, 27, 56, 18]
# ages.sort()
# print("O‘sish tartibi:", ages)

# ages.sort(reverse=True)
# print("Kamayish tartibi:", ages)

# #13
# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]

# new_numbers = list(set(numbers))

# print(new_numbers)


# #14
# numbers = (10, 50, 25, 5, 100, 75)

# print("Eng kichik qiymat:", min(numbers))
# print("Eng katta qiymat:", max(numbers))


# #15
# my_list = [10, 20, 30, 40, 50, 60]

# pairs = []

# for i in range(0, len(my_list), 2):
#     pairs.append((my_list[i], my_list[i+1]))

# print(pairs)



# #16
# alphabet = ('a', 'b', 'c', 'd', 'e', 'f', 'g')
# first_three = alphabet[0:3]
# last_three = alphabet[-3:]

# print("Birinchi 3 ta:", first_three)
# print("Oxirgi 3 ta:", last_three)



# #17
# names = ['Ali', 'Olim', 'Zarina', 'Jasur']

# for name in names:
#     print(name + " - talaba")


# #18
# temperatures = (22, 25, 28, 30, 27, 23)

# for temp in temperatures:
#     print(temp)


# #19
# my_list = [1, 5, 'banana', 10, 'apple', 20]

# total = 0
# for item in my_list:
#     if isinstance(item, int):
#         total += item

# print("Faqat raqamlar yig‘indisi:", total)


# #20
# my_list = [10, 20, 30]
# my_tuple = (40, 50, 60)

# new_list_first = my_tuple[0]
# new_tuple_first = my_list[0]

# my_list[0] = new_list_first
# my_tuple = (new_tuple_first,) + my_tuple[1:]

# print("Yangi list:", my_list)
# print("Yangi tuple:", my_tuple)





# #pythonda arifmetik va taqqoslash operatorlari
# #1
# a = float(input("1-son: "))
# b = float(input("2-son: "))

# natija = a - b
# print("Natija:", natija)


# #2
# a = float(input("1-son: "))
# b = float(input("2-son: "))

# tekshir = a > b
# print("a > b:", tekshir)


# #3
# a = float(input("1-son: "))
# b = float(input("2-son: "))

# tekshir = b >= a
# print("b >= a:", tekshir)


# #4
# a = float(input("1-son: "))
# b = float(input("2-son: "))

# natija = a / b
# print("Bo‘lish natijasi:", natija)


# #5
# a = int(input("1-son: "))
# b = int(input("2-son: "))

# natija = a // b
# print("Butun bo‘lish:", natija)


# #6
# a = int(input("1-son: "))
# b = int(input("2-son: "))

# qoldiq = a % b
# print("Qoldiq:", qoldiq)


# #7
# a = int(input("a: "))
# b = int(input("b: "))

# farq = (a ** b) - (b ** a)
# print("Farq:", farq)


# #8
# r = float(input("Radius: "))
# pi = 3.14

# L = 2 * pi * r
# print("Doira uzunligi:", L)


# #9
# uzunlik = float(input("Xona uzunligi (m): "))
# eni = float(input("Xona eni (m): "))
# qalinlik = float(input("Qalinlik (m): "))

# kub_beton = uzunlik * eni * qalinlik
# print("Kerakli beton (m^3):", kub_beton)


# #10
# masofa = float(input("Bosib o‘tilgan masofa (m): "))
# r = float(input("G‘ildirak radiusi (m): "))
# pi = 3.14

# aylana_uzunligi = 2 * pi * r
# aylanish_soni = masofa / aylana_uzunligi

# print("G‘ildirak aylanishi:", aylanish_soni)


# #11
# P = float(input("Kunlik mahsulot soni: "))
# N = float(input("Ishchilar soni: "))

# bir_ishchi_bir_soat = (P / N) / 24
# print("1 ishchi 1 soatda ishlab chiqaradi:", bir_ishchi_bir_soat)



# #list boyicha misollar
# #1
# numbers = [12, 45, 7, 89, 23, 56]

# eng_katta = max(numbers)
# print("Eng katta son:", eng_katta)


# #2
# eng_kichik = min(numbers)
# print("Eng kichik son:", eng_kichik)


# #3
# data = [1, 2, 3, 4]   
# n = int(input("Qo‘shiladigan son: "))

# length = len(data)

# if length % 2 == 0:
#     index = length // 2
# else:
#     index = length // 2

# data.insert(index, n)
# print(data)


# #4
# data = [6, 25, 91, 23, 72, 9, 18, 6]
# n = int(input("Son kiriting: "))

# data.append(n)
# print(data)


# #5
# data = [6, 25, 91, 23, 72, 9, 18, 6]
# n = int(input("Son kiriting: "))

# data.insert(0, n)
# print(data)


# #6
# data = [25, 91, 23, 72, 9, 18]

# a = int(input("Boshiga qo‘shiladigan son: "))
# b = int(input("Oxiriga qo‘shiladigan son: "))

# data.insert(0, a)
# data.append(b)

# natija = data[:2] + data[-2:]
# print("Natija:", natija)


# #7
# nums = [1, 2, 3, 4, 5, 7, 8, 9]

# for i in range(1, 10):
#     if i not in nums:
#         print("Yo‘qolgan son:", i)
#         break


# #if else amaliyot 
# #1
# a = int(input())
# if a > 0:
#     a += 1
# print(a)


# #2
# a = int(input())
# if a > 0:
#     a += 1
# else:
#     a -= 2
# print(a)


# #3
# a = int(input())
# if a > 0:
#     a += 1
# elif a < 0:
#     a -= 2
# else:
#     a = 10
# print(a)


# #3
# a = int(input())
# b = int(input())
# c = int(input())

# count = 0
# if a > 0: count += 1
# if b > 0: count += 1
# if c > 0: count += 1

# print(count)


# #4
# a = int(input())
# b = int(input())
# c = int(input())

# count = 0
# if a > 0: count += 1
# if b > 0: count += 1
# if c > 0: count += 1

# print(count)


# #5
# a = int(input())
# b = int(input())
# c = int(input())

# musbat = 0
# manfiy = 0

# if a > 0: musbat += 1
# elif a < 0: manfiy += 1

# if b > 0: musbat += 1
# elif b < 0: manfiy += 1

# if c > 0: musbat += 1
# elif c < 0: manfiy += 1

# print("Musbat:", musbat)
# print("Manfiy:", manfiy)


# #6
# a = int(input())
# b = int(input())

# if a > b:
#     print(a)
# else:
#     print(b)



# #7
# a = int(input())
# b = int(input())

# if a < b:
#     print(1)
# elif b < a:
#     print(2)
# else:
#     print(0)  


# #8
# a = int(input())
# b = int(input())

# if a >= b:
#     print(a, b)
# else:
#     print(b, a)


# #9
# A = float(input())
# B = float(input())

# if A > B:
#     A, B = B, A

# print(A, B)


# #10
# A = int(input())
# B = int(input())

# if A != B:
#     s = A + B
#     A = s
#     B = s
# else:
#     A = 0
#     B = 0

# print(A, B)


# #11
# A = int(input())
# B = int(input())

# if A != B:
#     m = max(A, B)
#     A = m
#     B = m
# else:
#     A = 0
#     B = 0

# print(A, B)


# #12
# a = int(input())
# b = int(input())
# c = int(input())

# print(min(a, b, c))


# #13
# a = int(input())
# b = int(input())
# c = int(input())

# ortacha = a + b + c - min(a, b, c) - max(a, b, c)
# print(ortacha)


# #14
# a = int(input())
# b = int(input())
# c = int(input())

# kichik = min(a, b, c)
# katta = max(a, b, c)

# print(kichik, katta)


# #15
# a = int(input())
# b = int(input())
# c = int(input())

# s = sorted([a, b, c])
# print(s[1], s[2])


# #16
# A = float(input())
# B = float(input())
# C = float(input())

# if A < B < C:
#     A *= 2
#     B *= 2
#     C *= 2
# else:
#     A = -A
#     B = -B
#     C = -C

# print(A, B, C)


# #17
# A = float(input())
# B = float(input())
# C = float(input())

# if (A < B < C) or (A > B > C):
#     A *= 2
#     B *= 2
#     C *= 2
# else:
#     A = -A
#     B = -B
#     C = -C

# print(A, B, C)


# #if amaliy
# #1
# yosh = int(input("Yosh: "))
# if yosh >= 18:
#     print("voyaga yetgan")
# else:
#     print("voyaga yetmagan")


# #2
# baho = int(input("Baho (2-5): "))
# if baho == 5:
#     print("a'lo")
# elif baho == 4:
#     print("yaxshi")
# elif baho == 3:
#     print("qoniqarli")
# elif baho == 2:
#     print("qoniqarsiz")
# else:
#     print("Noto‘g‘ri baho")


# #3
# oy = int(input("Oy raqami: "))
# if oy in (12, 1, 2):
#     print("Qish fasli")
# elif oy in (3, 4, 5):
#     print("Bahor fasli")
# elif oy in (6, 7, 8):
#     print("Yoz fasli")
# elif oy in (9, 10, 11):
#     print("Kuz fasli")
# else:
#     print("Noto‘g‘ri oy")


# #4
# t = float(input("Harorat: "))
# if t > 30:
#     print("havo issiq")
# elif 15 <= t <= 30:
#     print("havo iliq")
# else:
#     print("havo sovuq")


# #5
# kun = int(input("Hujjat muddati (kun): "))
# if kun > 5:
#     print("hujjat amal qilish muddati tugadi")
# else:
#     print("hujjat amal qilish muddati tugamagan")


# #6
# usul = input("To‘lov usuli (naqd/karta): ").lower()

# if usul == "naqd":
#     summa = input("Summa kiriting: ")
#     print("Summa qabul qilindi:", summa)
# elif usul == "karta":
#     parol = input("Parol kiriting: ")
#     print("Parol qabul qilindi")
# else:
#     print("Noto‘g‘ri usul")

# #7
# score = int(input("Baho (0-100): "))

# if score >= 90:
#     print("A")
# elif 80 <= score <= 89:
#     print("B")
# elif 70 <= score <= 79:
#     print("C")
# elif 60 <= score <= 69:
#     print("D")
# else:
#     print("F")


# #8
# yosh = int(input("Yosh: "))
# if yosh > 18:
#     print("Kattalar")
# else:
#     print("Bolalar")


# #9
# obhavo = input("Ob-havo (yomg'ir/qor/quyosh...): ").lower()

# if obhavo == "yomg'ir" or obhavo == "qor":
#     print("Ko'ylak kiyma")
# else:
#     print("Odatiy kiyinish mumkin")

# #10
# tolov = input("To‘lov turi (naqd/kartochka): ").lower()

# if tolov == "naqd":
#     print("Naqd to‘lov tanlandi")
# elif tolov == "kartochka":
#     print("Kartochka orqali to‘lov tanlandi")
# else:
#     print("Noto‘g‘ri tanlov")


# #11
# foiz = float(input("Baho (%): "))
# if foiz > 70:
#     print("Sertifikat olishingiz mumkin")
# else:
#     print("Sertifikat ololmaysiz")

# #12
# oy = int(input("Oy raqami: "))
# if oy in (12, 1, 2):
#     print("qish")
# elif oy in (3, 4, 5):
#     print("bahor")
# elif oy in (6, 7, 8):
#     print("yoz")
# elif oy in (9, 10, 11):
#     print("kuz")
# else:
#     print("Noto‘g‘ri oy")


# #13
# b1 = float(input("1-baho: "))
# b2 = float(input("2-baho: "))
# b3 = float(input("3-baho: "))

# avg = (b1 + b2 + b3) / 3

# if avg >= 4:
#     print("Yaxshi")
# elif avg >= 3:
#     print("O'rtacha")
# else:
#     print("Yomon")


# #14
# taom = input("Taom tanlang: ")
# if taom.strip() != "":
#     print("Tayyorlashga kirishamiz")
# else:
#     print("Taom tanlanmadi")


# #15
# yosh = int(input("Avtomobil yoshi: "))
# masofa = int(input("Yurgan masofa (km): "))





# if yosh > 10:
#     print("Ehtiyot qismlarni tekshiring")
# else:
#     print("Holati yaxshi bo‘lishi mumkin")

# #16
# yosh = int(input("Yosh: "))
# jins = input("Jins (erkak/ayol): ").lower()

# if yosh < 12:
#     print("Sovg'a: o'yinchoq")
# elif jins == "erkak":
#     print("Sovg'a: soat yoki sport anjom")
# elif jins == "ayol":
#     print("Sovg'a: gul yoki aksessuar")
# else:
#     print("Sovg'a: kitob")


# #17
# bal = int(input("Bal: "))
# if bal > 100:
#     print("Reytingni yangilang")
# else:
#     print("Reyting normal")

# #18
# soat = int(input("Soat (0-23): "))
# if 0 <= soat <= 23:
#     if soat >= 20 or soat < 6:
#         print("Xayrli tun")
#     else:
#         print("Xayrli kun")
# else:
#     print("Noto‘g‘ri soat")


# #19
# parol = input("Parol: ")
# if len(parol) < 8:
#     print("Parolni kuchaytiring")
# else:
#     print("Parol yaxshi")


# #20
# daromad = float(input("Daromad: "))
# qarz = float(input("Qarz: "))

# if daromad > qarz:
#     print("Kredit olish mumkin")
# else:
#     print("Kredit olish qiyin")

# #21
# yosh = int(input("Yosh: "))

# if yosh < 10:
#     print("Sport: suzish")
# elif yosh < 18:
#     print("Sport: futbol/basketbol")
# else:
#     print("Sport: fitnes/yugurish")

# #22
# vazn = float(input("Vazn (kg): "))
# boy = float(input("Bo'y (m): "))

# bmi = vazn / (boy ** 2)
# print("BMI:", bmi)

# if bmi < 18.5:
#     print("Ozg'in")
# elif bmi < 25:
#     print("Normal")
# elif bmi < 30:
#     print("Ortiqcha vazn")
# else:
#     print("Semizlik")


# #23
# reja = input("Yozgi ta'til rejasi bormi? (ha/yo'q): ").lower()
# if reja == "ha":
#     print("Yozda sayohatga chiqamiz")
# else:
#     print("Reja yo‘q ekan")

# #24
# son = int(input("Bajarilgan ishlar soni: "))
# if son > 5:
#     print("Yaxshi natija")
# else:
#     print("Yana harakat qiling")

# #25
# kitob = input("Kitob nomi: ").lower()
# mashhur = ["alpomish", "o'tkan kunlar", "harry potter", "kichkina shahzoda"]

# if kitob in mashhur:
#     print("Buni o'qiganman")
# else:
#     print("O'qimaganman")


# #26
# jamoa = input("Sevimli jamoa: ")
# yutdimi = input("Jamoa yutdimi? (ha/yo'q): ").lower()

# if yutdimi == "ha":
#     print("Tabriklaymiz!")
# else:
#     print("Keyingi safar yutadi")


# #27
# xarajat = float(input("Xarajat: "))
# daromad = float(input("Daromad: "))

# if xarajat < daromad:
#     print("Foyda")
# else:
#     print("Zarar")

# #28
# tajriba = float(input("Ish tajribasi (yil): "))
# if tajriba < 2:
#     print("Yosh mutaxassis")
# else:
#     print("Tajribali mutaxassis")

# #29
# natija = int(input("Ish natijasi (0-100): "))

# if natija >= 90:
#     print("Mukammal")
# elif natija >= 70:
#     print("Yaxshi")
# else:
#     print("Qoniqarli")


# #30
# qiymat = float(input("Mahsulot qiymati ($): "))
# if qiymat > 100:
#     print("Boj to'lashingiz kerak")
# else:
#     print("Boj kerak emas")


# #31
# yosh = int(input("Yosh: "))
# vazn = float(input("Vazn (kg): "))

# if yosh < 18 or vazn > 120:
#     print("Uchish mumkin emas")
# else:
#     print("Uchish mumkin")

# #32
# t = float(input("Harorat: "))
# if t < 0:
#     print("Qishda qizish")
# else:
#     print("Normal")

# #33
# daraja = input("Tayyorgarlik yetarlimi? (ha/yo'q): ").lower()
# if daraja != "ha":
#     print("Ko'proq o'qish kerak")
# else:
#     print("Tayyorgarlik yaxshi")


# #34
# talab = input("Talab yuqorimi? (ha/yo'q): ").lower()
# if talab == "ha":
#     print("Savdo muvaffaqiyatli")
# else:
#     print("Talab past")


# #35
# tayyor = input("Darsga tayyormisiz? (ha/yo'q): ").lower()
# if tayyor != "ha":
#     print("Boshqa darslar oling")
# else:
#     print("Zo‘r, davom eting")

# #36
# dost = int(input("Do‘stlar soni: "))
# if dost < 5:
#     print("Dostlar orttirishingiz mumkin")
# else:
#     print("Do‘stlar yetarli")





# #Shart operatorlari
# #1
# a = float(input("a: "))
# b = float(input("b: "))
# c = float(input("c: "))

# eng_katta = max(a, b, c)
# print("Eng katta son:", eng_katta)


# #2
# yil = int(input("Yil: "))

# kabisa = (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0)

# if kabisa:
#     print("Kabisa yili")
# else:
#     print("Kabisa yili emas")


# #3
# baho = int(input("Baho (0-100): "))

# if 90 <= baho <= 100:
#     print("A")
# elif 80 <= baho <= 89:
#     print("B")
# elif 70 <= baho <= 79:
#     print("C")
# elif 60 <= baho <= 69:
#     print("D")
# elif 0 <= baho <= 59:
#     print("F")
# else:
#     print("Noto‘g‘ri baho")




# #4
# harorat = float(input("Harorat (°C): "))

# if harorat > 20:
#     print("Yoz fasli")
# else:
#     print("Qish fasli")


# #5
# kun = int(input("Hafta kuni raqami (1-7): "))

# if kun == 1:
#     print("Dushanba")
# elif kun == 2:
#     print("Seshanba")
# elif kun == 3:
#     print("Chorshanba")
# elif kun == 4:
#     print("Payshanba")
# elif kun == 5:
#     print("Juma")
# elif kun == 6:
#     print("Shanba")
# elif kun == 7:
#     print("Yakshanba")
# else:
#     print("Noto‘g‘ri raqam")

# #6
# raqam = input("9 xonali telefon raqami: ")

# if len(raqam) == 9 and raqam.isdigit():
#     if raqam[0] == '9':
#         print("Beeline")
#     elif raqam[0] == '8':
#         print("Ucell")
#     elif raqam[0] == '7':
#         print("UzMobile")
#     else:
#         print("Noma'lum operator")
# else:
#     print("Noto‘g‘ri raqam kiritildi")


# #7
# oy = int(input("Oy (1-12): "))

# if oy in (12, 1, 2):
#     print("Qish")
# elif oy in (3, 4, 5):
#     print("Bahor")
# elif oy in (6, 7, 8):
#     print("Yoz")
# elif oy in (9, 10, 11):
#     print("Kuz")
# else:
#     print("Noto‘g‘ri oy raqami")


# #8
# baho = int(input("Baho (0-100): "))

# if 80 <= baho <= 100:
#     print("A'lo")
# elif 60 <= baho <= 79:
#     print("Yaxshi")
# elif 40 <= baho <= 59:
#     print("Qoniqarli")
# elif 0 <= baho <= 39:
#     print("Qoniqarsiz")
# else:
#     print("Noto‘g‘ri baho")


# #9
# summa = int(input("Xarid summasi (so'm): "))

# if summa > 100000:
#     print("10% chegirma")
# elif 50000 <= summa <= 100000:
#     print("5% chegirma")
# else:
#     print("Chegirma mavjud emas")


# #10
# tezlik = float(input("Tezlik (km/soat): "))

# if tezlik > 60:
#     print("Tezlikni kamaytiring")
# elif 40 <= tezlik <= 60:
#     print("Tezlik mos")
# else:
#     print("Tezlashishingiz mumkin")



# #1
# yigindi = 0

# while True:
#     son = int(input("Son kiriting (0 to‘xtatadi): "))
#     if son == 0:
#         break
#     if son > 0:
#         yigindi += son

# print("Yig‘indi:", yigindi)


# #2
# A = int(input("A: "))
# B = int(input("B: "))

# yigindi = 0
# for i in range(A, B + 1):
#     yigindi += i

# print("Yig‘indi:", yigindi)


# #3
# numbers = []

# n = int(input("Nechta son kiritasiz: "))

# for i in range(n):
#     son = int(input("Son: "))
#     numbers.append(son)

# print("Hosil bo‘lgan list:", numbers)


#4
# x = [1, 2, 3, 14, 5, 6, 6, 7]

# print("Eng katta element:", max(x))


# #5x = [1, 2, 3, 14, 5, 6, 6, 7]

# eng_katta = max(x)
# index = x.index(eng_katta)

# print("Eng katta element indeksi:", index)

# #6
# son = int(input("Son kiriting: "))

# xonalar_soni = len(str(abs(son)))
# print("Xonalar soni:", xonalar_soni)




