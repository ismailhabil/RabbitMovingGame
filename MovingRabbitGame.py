#Naive Solution..........
# print("Welcome to place the Rabbit")
# list_tree = [["🌳", "🌳", "🌳"],["🌳", "🌳", "🌳"],["🌳", "🌳", "🌳"]]
# print(f"{list_tree[0]}\n{list_tree[1]}\n{list_tree[2]}")

# place = input("Where should the rabbit go? 🐇\nPlease choose a row (1, 2, 3) and a column (1, 2, 3): ")
# if(int(place[0]) == 1):
#     if(int(place[1]) == 1):
#         list_tree[0].remove("🌳")
#         list_tree[0].insert(0,"🐇")
#     elif(int(place[1]) == 2):
#         list_tree[0].remove("🌳")
#         list_tree[0].insert(1,"🐇")
#     elif(int(place[1]) == 3):
#         list_tree[0].remove("🌳")
#         list_tree[0].insert(2,"🐇")
# elif(int(place[0]) == 2):
#     if(int(place[1]) == 1):
#         list_tree[1].remove("🌳")
#         list_tree[1].insert(0,"🐇")
#     elif(int(place[1]) == 2):
#         list_tree[1].remove("🌳")
#         list_tree[1].insert(1,"🐇")
#     elif(int(place[1]) == 3):
#         list_tree[1].remove("🌳")
#         list_tree[1].insert(2,"🐇")
# elif(int(place[0]) == 3):
#     if(int(place[1]) == 1):
#         list_tree[2].remove("🌳")
#         list_tree[2].insert(0,"🐇")
#     elif(int(place[1]) == 2):
#         list_tree[2].remove("🌳")
#         list_tree[2].insert(1,"🐇")
#     elif(int(place[1]) == 3):
#         list_tree[2].remove("🌳")
#         list_tree[2].insert(2,"🐇")
# else:
#     print("Invalid Entry, please enter correct input")
# print("\n\tSuccess....\n")
# print(f"{list_tree[0]}\n{list_tree[1]}\n{list_tree[2]}")
#---------------------------------------------------------
#Better Solution
print("Welcome to place the Rabbit")
list_tree = [["🌳", "🌳", "🌳"],["🌳", "🌳", "🌳"],["🌳", "🌳", "🌳"]]
print(f"{list_tree[0]}\n{list_tree[1]}\n{list_tree[2]}")

place = input("Where should the rabbit go? 🐇\nPlease choose a row (1, 2, 3) and a column (1, 2, 3): ")

list_tree[int(place[0]) - 1][int(place[1]) - 1] = "🐇"

print("\n\tSuccess....\n")
print(f"{list_tree[0]}\n{list_tree[1]}\n{list_tree[2]}")