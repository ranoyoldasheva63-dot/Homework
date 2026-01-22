# #1.Royxatdan elementlarni ochirish 
# fruits = ["apple","banana","cherry","date","elderberry"]
# fruits.remove('apple')
# print(fruits)

# #2.Juft sonlarni ochirish royxatdagi barcha juft sonlarni ochiring
# number = [1,2,3,4,5,6,7,8,9,10]
# print(number[0::2])

# #3.Slincing va del yordamida ochirish Royxatdagi 3index boshlab 5indeksgacha bolgan elementlar ochiring
# my_list = [10,20,30,40,50,60,70,80]
# del my_list[3:6]
# print(my_list)

# #4.Index boyicha elemtni ochirish berilgan royxatdagi 2-indeksdagi elementni ochiring
# cities = ["New York","London","Tokyo","Moscow","Paris"]
# del cities[2]
# print(cities)

# #5 Royxatdagi birinchi va oxirigi elementni ochiring.
# number = [5,10,15,20,25]
# del number [0::3]
# print(number)

#6 Royxatdan barcha elemtlarni ochirib faqat bitta elemtni qoldiring
# fruits = ["apple","banana","cherry","date","elderbery"]
# b = fruits.pop(1)
# fruits.clear()
# fruits.append(b)
# print(fruits)

#7.berilgan royxatni toliq boshating
# items = [1,2,3,4,5]
# items . clear ()
# print(items)

#8.royxatdagi biror elementni olib uni oxirigi orniga kochiring.
# cars = ["Toyota","Ford","BMW","Audi"]
# cars.reverse()
# print(cars)

#9Royxatdagi barcha elementlarni teskari tarribga keltiring
# number = [1,2,3,4,5]
# number.reverse()
# print(number)

#10 quiyda tupl'ni yarating 
# fruits = ('apple','banana','cherry','orange','kiwi')
# print(fruits)

#11.Tuple'dagi birinchi va oxirigi elementlarni chiqaring
# number = (1,2,3,4,5,6)
# print(number[0], number[-1])

#12.tuple'dagi uchinchi elementni toping.
# number = (1,2,3,4,5)
# print(number[2])

#13.quiydagi tuple'ni yarating 
# number = (1,2,3,4,5,6,2)
# print(number)

#14.tuple'da necha 2 borligni toping 
# number = (1,2,2,3,4)
# print(number.count(2))

#15.tupledagi 5 qaysi indeksda ekanini ekanini aniqlang
# number = (1,2,3,4,5,6)
# print(number.index(6))

#16 quyidagi tupe'ni yarating
# colors = ('red','green','blue')
# print(colors)

#17.uni royxatga aylantiring va unga yangi element qoshing
# colors = ('red','green','blue','yellow')
# print(colors)

#18.royxatni qaytadan tupega ozgarting
# my_list = (1,2,3)
# my_tuple = tuple(my_list)
# print(my_tuple)

#19.Quyidagi tuple'ni yarating
# letters = ('a','b','c','d','e')
# print(letters)

#20.tuple'dagi elementlarni teskari qilib chiqaring 
# letters = ['a','b','c','d']
# letters.reverse()
# print(letters)

#21.quyidagi tupe'lni yarating 
# nestes_tuple = (1,2,(3,4),5,6)
# print(nestes_tuple)

#22.ichkaridagi tuple'dagi ikkinchi elementni chiqaring
# nestes_tuple = (1,2,(3,4),5,6)
# print("Ichki tuple:", nestes_tuple[2])

#23 Tuple'dagi barcha elementlarni chiqardigan sikl yozing 
# data = (10, 20, 30, 40, 50)
# print(data)

#24.quyidagi tuple'ni yarating
# my_tuple = (10,20,30,40,50)
# print(my_tuple)

#25,Tuple'ni royxatga ozgartiring va 60 raqamini qoshing
# data = (10, 20, 30, 40, 50)   

# my_list = list(data)           
# my_list.append(60)             

# print("Natija:", my_list)

#26.royxatni yana tuplega ozgarting va natijani ekranga chiqaring
# my_list = [10, 20, 30, 40, 50]

# my_tuple = tuple(my_list)

# print("Tuple ko'rinishida:", my_tuple)

#27.Ikkita tuple yarating: 
# tuple1 = (1, 2, 3)
# tuple2 = (4, 5, 6)

# print(tuple1)
# print(tuple2)

#28.ikkala tup'lni birlashtirib yangi tuple hosil qiling
# tuple1 = (1, 2, 3)
# tuple2 = (4, 5, 6)

# new_tuple = tuple1 + tuple2
# print(new_tuple)

#29.Quyidagi listni yarating 
# number = [10,20,30,40,50]
# print(number)

#30.Listagi birinchi elementni 100ga ozgarting
# number = [10,20,30,40,50]
# number[0] = 100
# print(number)

#31.listning oxiriga 60ni qoshing
# number = [10,20,30,40,50]
# number.append(60)
# print(number)

#32listning uzunigini aniqlang va ekranga chiqaring.
# number = [10,20,30,40,50]
# uzunlik = len(number)
# print("List uzunligi:", uzunlik)

#33.quiydagi listni yarating
# fruits = ['apple','banana','cherry']
# print(fruits)

#34.listga orange va kivi meavalrni qoshing
# fruits = ['apple','banana','cherry']
# fruits.append('orange')
# fruits.append('kiwi')
# print(fruits)

#35.bananani mangoga o'zagrtiring
# fruits = ['apple','banana','cherry']
# fruits[1] = 'mango'
# print(fruits)

#36.listdagi barcha mevalarni alfabetik taribda joylang.
# fruits = ['apple', 'cherry', 'mango', 'kivi', 'orange']

# fruits.sort()
# print("Tartiblangan mevalar:", fruits)

#37.quyidagi listni yarating:
# students = ['Ali','Olim','Zarina','Jasur']
# print(students)

#38.Zarina qaysi indeksda ekanini toping.
# students = ['Ali','Olim','Zarina','Jasur']
# zarina_index = students.index('Zarina')
# print("Zarina indeksi:", zarina_index)


#39.listdagi birinchi va oxirgi elementlarni chiqaring
# students = ['Ali','Olim','Zarina','Jasur']
# birinchi = students[0]
# oxirgi =   students[-1]
# print("Birinchi talaba:", birinchi)
# print("Oxirgi talaba:", oxirgi)

#40.Quyidagi tuple'ni yarating: my_tuple = (5, 10, 15, 20, 25).
# my_tuple = (5, 10, 15, 20, 25)
# print(my_tuple)

#41Tuple'dagi uchinchi elementni chiqaring.
# my_tuple = (5, 10, 15, 20, 25)
# uchinchi = my_tuple[2]
# print("Uchinchi element:", uchinchi)

#42Tuple'da nechta element borligini aniqlang.
# my_tuple = (5, 10, 15, 20, 25)
# uzunlik = len(my_tuple)
# print("Tuple uzunligi:", uzunlik)

#43.Quyidagi tuple va listni yarating:
# my_tuple = (1, 2, 3)
# my_list = [1, 2, 3]
# my_list: list[int]

# print(my_list)

#44. Listga 4 raqamini qo'shing, lekin tuple'ga qo'shib bo'lmasligini tushuntiring.
# my_tuple = (1, 2, 3)
# my_list = [1, 2, 3]
# my_list.append(4)
# print("Tuple:", my_tuple)

#45.3. List va tuple o'rtasidagi asosiy farqlarni tushuntirib bering.
# my_tuple = (1, 2, 3)
# my_list = [1, 2, 3]
# print("List:", my_list)

#46.Quyidagi tuple'ni yarating: colors = ('red', 'green', 'blue').
# colors = ('red', 'green', 'blue')
# color_list = list(colors)
# color_list.append('yellow')
# new_colors = tuple(color_list)
# print("Yangi tuple:", new_colors)

#47.Quyidagi listni yarating: numbers = [5, 10, 15, 20, 25].
#Listga 30 raqamini qo'shing va listdagi elementlarni teskari tartibda joylang.
#Shuningdek, tuple yaratib, uni ham teskari qilib chiqaring: my_tuple = (10, 20, 30, 40).
# numbers = [5, 10, 15, 20, 25]
# numbers.append(30)
# numbers.reverse()
# print("Teskari list:", numbers)

# my_tuple = (10, 20, 30, 40)
# reversed_tuple = my_tuple[::-1]
# print("Teskari tuple:", reversed_tuple)

#48.Quyidagi tuple va listni yarating:
# num_list = [10, 20, 30, 40]
# num_tuple = (50, 60, 70, 80)
# combined = num_list + list(num_tuple)
# max_value = max(combined)
# min_value = min(combined)
# print("Yangi ro'yxat:", combined)
# print("Eng katta qiymat:", max_value)
# print("Eng kichik qiymat:", min_value)





































