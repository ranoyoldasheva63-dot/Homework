# save_pass = 12345

# input_password = int(input("enter your password:"))
# if input_password == save_pass:
    # print("ok")




# son = int(input("#xonali son kirtiing:"))
# yuz = son // 100
# on = (son // 10) % 10
# bir = son % 10 
# if yuz > on + bir:
    # print("zor")
# else:
    # print("yomon")



# n = int(input("Talani bahosi kiriting:"))
# if n == 5:
    # print("A")
# elif n == 4:
    # print("b")
# elif n == 3:
    # print("c")
# else:
    # print("Abc")



menu = input("OSh","sho'rba", "mastava","shashlik")
price = [34000,25000,23000, 20000]
print("Menu:")
print(f"1-{menu[0]}:{price[0]}")
print(f"2-{menu[1]}:{price[1]}")
print(f"3-{menu [2]}{price[2]}")
print(f"4-{menu[3]}:{price[3]}")

tanlov_menu = int(input("tanlovmenu:"))
if tanlov_menu >=1 and tanlov_menu <=4:
   print(f"Siz{menu[tanlov_menu - 1]}")
   
   sum = float(input("sizdan qancha pul bor:"))
   
   if sum >= price [tanlov_menu - 1]:
    sum -= price [tanlov_menu -1]
    print(f"Siz: {menu[tanlov_menu -1]} sotib olasiz")
    print(f"Sizda :{sum}som qodli")
   else:
      yetarli_emas = price[tanlov_menu -1] - sum
      print(f"sizda:{yetarli_emas} som kam ")
else:
      print(f"1dan 3gacha raqam tanlang....")
