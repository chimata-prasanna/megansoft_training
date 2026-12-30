# Lambda Functuions(sorted(iterable, key=None, reverse=False))
# ex......
# numbers = [50, 20, 80, 10, 40]
# numbers.sort()
# print(numbers)

# Without lambda (verbose for a one-time rule)
def get_score(student):
    return student["score"]
students = [
    {"name": "Prasanna", "score": 85},
    {"name": "Harshitha", "score": 95},
    {"name": "Ganesh", "score": 65},
    {"name": "Alekhya", "score": 75}
]
print(students)
print(sorted(students, key=get_score))
# # With lambda (clean and idiomatic)
sorted(students, key=lambda s: s["score"])

# ex....
products = [("Laptop", 55000), ("Mouse", 500), ("Phone", 20000)]
def get_price(p):
    return p[1]
print(sorted(products, key=get_price))
# Lambda
print(sorted(products, key=lambda p: p[1]))

# ex...
prices = [100, 250, 400]
result = []
for p in prices:
    result.append(round(p * 1.18,2))
print(result)
# Lambda
print(list(map(lambda p: round(p * 1.18, 2), prices)))

# ex...
def result(marks):
    if marks >= 35:
        print("pass")
    else:
        print("fail")
# Lambda
result = lambda marks: "Pass" if marks >= 35 else "Fail"
print(result(20))