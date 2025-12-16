# # R 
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



#v
# n = 4  # qatorda soni
# m = 7  # ustunda soni
# i, j = 0, m - 1

# for row in range(n):
    # for col in range(m):
        # if row == col or (row == i and col == j):
            # print("*", end="")
        # else:
            # print(" ", end="")
    # i += 1
    # j -= 1
    # print()




 # A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()





#3
 # A
# for row in range(7):
#     for col in range(5):
#         if ((col == 0 or col == 4) and row != 0) or ((row == 0 or row == 3) and (col > 0 and col < 4)):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



#N
#for row in range(6):
#     for col in range (6):
#         if col==0 or col==5 or (row== col and (col>0 and col<5)):
#             print("*",end="")
#         else:
#             print(end="")
#     print()





#v
#  n = 4  # qatorda soni
# m = 7  # ustunda soni
# i, j = 0, m - 1

# for row in range(n):
    # for col in range(m):
        # if row == col or (row == i and col == j):
            # print("*", end="")
        # else:
            # print(" ", end="")
    # i += 1
    # j -= 1
    # print()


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




# z
# for row in range(7):
#     for col in range(5):
#         if row == 0 or row == 6 or col == 4 - row:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# # i
# for row in range(7):
#     for col in range(5):
#         if row == 0 or row == 6 or col == 2:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()





















