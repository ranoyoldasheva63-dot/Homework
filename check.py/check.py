password = ()
parol = input("Plastik kartangiz parolini kiriting:")
print(("Parol qabul qilindi"))

bosh_menu = ()
print("---Bosh Menyu---")
print("1.Balansni tekshirish")
print("2.Naqd pul olish")
print("3.MSM xabr ulash")
print("4.Parolni o'zgartirish")
print("5.Mobil aloqa uchun to'lov")
print("6.kredit to'lovlari")
print("7.Komunal to'lovlar")
print("8.dasturdan chiqish")

tanlov = input("Tanlovingiz (1-8):")

if tanlov == "1":
    balansni_tekshirish = () 
    print("balasingizda 1250000 so'm mablag bor.")
    input("Orqaga qaytish uchun enter bosing...")
elif tanlov == "2":
    print("Naqd pul olish")

    print("1.50ming")
    print("2.100ming")
    print("3.150ming")
    print("4.200ming")
    print("5.300ming")
    print("6.400ming")
    print("5.Boshqa summa")

    summa = input("tanlov:")
    print("pul berilmoqda...")
elif tanlov =="3":
    print("1.SMS xabarni o'chirish")
    print("2.SMS xanarni yoqish")
    sms = input("tanlov:")
    print("Sozlama o'zgartiriladi")
elif tanlov =="4":
    yangi = input("yangi parolni kiriting:")
    print("Sozlama o'zgartirildi")
elif tanlov =="5":
    print("Mobil aloqa uchun to'lov:")
    print("1.Uzmobile")
    print("2.Beeline")
    print("3.Ucell")
    print("4.UMS")
    print("5.Perfectum")
    
    operator = input("Tanlov:")
    print("To'lov amalga oshirildi")
elif tanlov =="6":
    kredit = input("Kredit raqamni kiriting:")
    print("To'lov amalga oshirildi")
elif tanlov =="7":
    print("Komunal to'lovlar:")
    print("1.Elektr energiyasi")
    print("2.gaz")
    print("3.suv")
    komunal = input("Tanlov:")
    print("Tolov amalga oshirildi")
elif tanlov =="8":
    print("daturdan chiqildi. Xayri!")





    
