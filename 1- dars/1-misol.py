#strain sart matin 

#matin = "Men dasrga kech keldim"
#matin = 34

#print(type(matin))

  
#Avtomobil 100 km ga x-litr bezin sarf qiladi 
#y masofaga qancha benzin sarf qiladi 

# x = float(input("x:"))
# y = int(input("y:"))

# km = x / 100

# qb = km * y 
# summa_80 = qb * 9200
# summa_92 = qb * 1100
# summa_95 = qb * 1300
# print(f"Siz agar 80 benzinda yursaniz:{ summa_80}")
# print(f"Siz agar 92 benzinda yursangiz:{summa_92}")b
# print(f"Siz agar 95 benzinda yursangiz:{summa_95}")


# n = int(input("n:"))
# a = int(input("a:"))
# b =int(input("b:"))
# sovgani_narxi = int(input("Sovga narxi:"))
# jam_summa = n+a+b
# summa=jam_summa>=sovgani_narxi
# result = jam_summa >= sovgani_narxi
# print(f"jami yigilgan summa:{result}")
# print(f"ular sotib olishdimi:{result}")


# 1.Uzunlik L santimertda berilgan. Undan toliq metrlar sonini aniqlovchi programma tuzilsin (1m =100cm)
# L = int(input("santimetrda:"))
# metr = L // 100
# print("Toliq metrlar soni:",metr)

#2.ogirlik M kilogramda berilgan.Undagi toliq tonnalrni sonini aniqlovchi programma tuzilsin(1t=1000kg)
# M = int(input("kilogram:"))
# Tonna = M // 1000
# print("Toliq Tonna son:",Tonna)

#3.Faylning hajmi baytlarida berilgan.Bolib butunni olish operatsiyasidan foydalanib fayl hajmining toliq kilobaytlaridan ifodalovchi programma tuzilsin(1kb=1024bayt)
# B = int(input("Baytni kiriting:"))
# kb = B //1024
# print("Toliq kilobayt:",kb)

#4.A va B (A > B) musbat sonlarni berilgan.A kesmada, B Kesmani necha marta joylashtirish mumkin. A kesmada B kesmaning joylashmagan qismnini aniqlovchi programma tuzing.
# A = int(input("A ni kiriting:"))
# B = int(input("B ni kiriting:"))
# natija = A // B
# print("B kesma necha marta joylashadi:", natija)

#5.A va B (A > B) musbat sonlar berilgan. A kesmada, B kesmani necha marta joylashtirish mumkin.
# A = int(input("A ni kiriting:"))
# B = int(input("B ni kiriting:"))
# qoldiq = A % B
# print("Joylashmay qolgan qism:",qoldiq)

#6.Ikki xonali son berikgan. Oldin uning onliklar xonasidagi raqamni, song birlar xonasidagi raqamni chiqaruvchi programma tuzilin.
# son = int(input("Ikli xonali son kiriting:"))
# onlik = son // 10
# birlik = son % 10
# print("onlik:", onlik, "birlik:",birlik)

#7.ikki xonali son berilgan.Uning raqamlari yigindisini aniqlovchi programma tuzilsin.
# son = int(input("Ikki xonali son kiriting:"))
# yigindi = (son% 10) * 10 + (son // 10)
# print("Raqamlari orin almashtirilgan son:",yigindi)

#8.Ikki sonali son berilgan.Uning raqamlarni ornini almashtirishda hosil bolgan sonni aniqlovchi programma tuzilsim.
# son = int(input("Ikki xonali son kiriting:"))
# teskari = (son % 10 ) * 10 +(son//10)
# print("RAqamlari orin almashtirilgan son:",teskari)

#9.Uch xonali son berilgan. Uning yuzlar xonadagi raqamini aniqlovchi programma tuzilsin.
# son = int(input("Uch xonali son kiriting:"))
# print("yuzlar xonasi:", son//100)

#10.Uch xonalison berilgan oldin uni birliklar xonasidagi raqamni song onliklar xonasidagi raqamni chiqaruvchi programma tuzilsin.
# birlik = son % 10
# onlik = (son//10) % 10 
# print("Birinchi birliklar:",birlik)
# print("keyin onliklar:",onlik)


#11.Uch xonali son berilgan. Uning raqamlar yigindisini aniqlovchi programma tuzilsin.
# son = int(input("Uch xonali son kirting:"))
# yigindi = (son//100) + ((son // 10) % 10) + (son % 10)
# print("Raqamlar yigindisi:",yigindi)


#12.Uch xonali berilgan.Uning raqamlarini teskari tartibda yoziwda hosil bolgan sonni aniqlovchi programma tuzilsin.
# son = int(input("Uch xonali son kiriting:"))
# teskari = son[:: -1])
# print("teskari yozilgani son:",teskari)


#13.Uch xonali son berilgan.Uning chapdan birinchi raqanini ochirib ong tarafiga yozishdan hosil bolgan sonni aniqlovchi programma tuzilsin.
# son = int(input("Uch xonali son kiriting:"))
# a = son//100
# b = (son// 10) % 10
# c = son % 100
# yangi = b * 100 + c * 10 + a
# print("Chapdagi raqamni orniga ortkazilgan hosil bolgan son:",yangi)


#14.Uch xonali son berilgan. Uning Ongdan birinchi raqamini ochirib chap tarafiga yozishdan hosil bolgan sonni aniqlovchi programma tuzilsin.
# son = int(input("Uch xonali son kiriting:"))
# a = son // 100
# b = (son//10) % 10
# c = son % 10 
# yangi = c * 100 + a * 10 + a 
# print("ondagi raqamni chapga otkazilgandan hosil bolgan son:", yangi)


#15.Uch xonali berilga. Uning onliklar xonasidagi raqam bilan yuzliklar xonasidagi raqamni almashtirishdan hosil bolgan sonni aniqlovchi programma tuzilsin.(kirish =123; Natija=213)
# son = int(input("Uch xonali son kiriting (masalan 123):"))
# a = son // 100
# b =(son // 10 ) % 10
# c = son % 10
# yangi = c * 100 + b * 10 + a 
# print("onliklar bilan yuzliklar almashtirilgandan keyingi son:",yangi )

#16.Uch xonali son berilgan Uning onliklar xonasidagi raqam bilan birliklar xonasidagi raqamni almashtishdan hosil bolgan sonni aniqlovchi programma tuzilsin.(kirish=123; natija=132)
# son = int(input("Uch xonalii son kiriting (masalan 123):"))
# a = son // 100
# b = (son //10) % 10
# c = son % 10
# yangi = a * 100 + c * 10 + b 
# print("onliklar bilan birliklar almashtirilgan hosil bolgan son:",yangi)


#17. 999 dan katta bolgan son berilgan. Bir marta bolib butunni va bolib qoldiqni olish operatsiyasidan foydalanib berilgan sonni yuzliklar xonasidagi sonni aniqlovchi programma tuzilsin.
# son = int(input("999 dan katta son kiriting:"))
# yuzlik = (son // 100) % 10 
# print("Yuzliklar xonasidagi raqam:",yuzlik)

#18. 999 dan kotta nolgan son berilgan. Bir marta bolib butunni va bolib qoldiqni olish opertsiyasidan foydalanib berilgan sonni mingliklar xonasidagi sonni aniqlovchi programma tuzsilsin.
# son = int(input("999 dan katta son kiriting:"))
# minglik = son // 1000
# qoldiq = son % 1000
# print("Mingliklar soni:", minglik)
# print("Qoldiq:", qoldiq)