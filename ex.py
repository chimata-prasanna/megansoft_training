# Shallow Copy
# import copy
# list1 = [[10, 20], [30, 40]]
# list2 = copy.copy(list1)
# list2[0][0] = 100
# print("Original:", list1)
# print("Copied:", list2)
# # ex....
# import copy
# cart = [["Shirt",2],["Shoes",1],["Bag",3]]
# order_cart = copy.copy(cart)
# order_cart[0][1] = 5
# print("Original Cart:", cart)

# # ex....
# import copy
# patients = [["Ravi", 101, "Fever"],["Priya", 102, "Cold"],["Ganesh", 103, "Headache"]]
# doctor_records = copy.copy(patients)
# doctor_records[1][2] = "High Fever"
# print("Doctor Records:", doctor_records)

# # ex....
# students=[["prasanna",90],["madhuri",50]]
# new_list=copy.copy(students)
# new_list[0][1]=130
# new_list[1][0]="hema"
# new_list.append(["vyshu",150])
# print(new_list)
# print(students)

# # ex....
# person={"name":"prasanna","hobbies":["practising"]}
# twin=person.copy()
# twin["name"]="hema"
# twin["hobbies"].append("dancing")
# print(person)
# print(twin)

# # ex...
# import copy
# priya_cart = ["Rice", ["Apple", "Banana"], 500]
# my_cart = copy.copy(priya_cart)
# my_cart[0] = "Wheat"
# my_cart[1].append("Mango")
# my_cart[2] = 700
# my_cart.append("Milk")
# print(priya_cart)
# print(my_cart)

# ex...
import copy
a = [[1, 2], [3, 4]]
b = copy.copy(a)
b[0] = [7, 8]
b[0].append(9)
b[1].append(5)
print(a)
print(b)

# # ex...
# board = [["X", " "], [" ", "O"]]
# trial = copy.deepcopy(board)
# trial[0][1] = "X"
# print(board[0]) 

# # ex...
# import copy
# a = [[1, 2], [3, 4]]
# b = copy.deepcopy(a)
# b[0][0] = 100
# print(a) 
# print(b)  

# # ex...
# a = [1, [2, [3, [4]]]]
# b = copy.deepcopy(a)
# b[1][1][1].append(5)
# print(a)  
# print(b) 

# ex...
import copy
friend_list = [["Milk", "Bread"], ["Apple", "Banana"]]
my_list = copy.deepcopy(friend_list)
my_list[1].append("Mango")
print(friend_list)  
print(my_list)      