#  check emp eligibility (for loop)
ages=[18,35,24,20,45,58]
result=[]
for age in ages:
    if age>=18:
        result.append("eligible")
    else:
        result.append("not eligible")
print(result)
# comprehenssion
ages=[18,35,24,20,45,58]
result=["eligible" if age>=18 else "not eligible" for age in ages]
print(result)

# check sal eligibility (for loop)
# salarys=[20000,30000,18000,45000,13000]
# eligible=[]
# for sal in salarys:
#     if sal>=20000:
#         eligible.append("eligible")
#     else:
#         eligible.append("not eligible")
# print(eligible)
# # comprehenssion
# eligible=["eligible" if sal>=20000 else "not eligible" for sal in salarys]
# print(eligible)


# railway reservation system (for loop)
# seats = {
#     1: "Booked",
#     2: "Available",
#     3: "Booked",
#     4: "Available",
#     5: "Available"
# }
# available = []
# for seat, status in seats.items():
#     if status == "Available":
#         available.append(seat)
# print(available)
# # comprehenssion
# available =[seat for seat,status in seats.items() if status == "Available"]
# print(available)


students = {
    "Ravi": 85,
    "Priya": 28,
    "Ganesh": 65,
    "Sneha": 32,
    "Harish": 90
}
passed=[]
for name,marks in students.items():
    if marks >= 35:
        passed.append(name)
print(passed)
# comprehenssion
passed = {name: marks for name, marks in students.items() if marks >= 35}
print(passed)

# ex...
age = [24, 12, 37, 18]
eligible = []
for i in range(len(age)):
    if age[i] > 18:
        eligible.append(i)
print("Eligible for vote:", eligible)
# 
age = [24, 12, 37, 18]
eligible = [i for i in range(len(age)) if age[i] > 18]
print("Eligible for vote", eligible)

# ex.....
numbers = [10, 20, 10, 30, 20, 40, 50, 30]
unique={i for i in numbers}
print(unique)
number = [10, 15, 20, 25, 30, 35, 40, 45]
con={n for n in number if n%5==0 and n>20}
print(con)