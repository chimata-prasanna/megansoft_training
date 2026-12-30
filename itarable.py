# books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)
# bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
# print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)
# print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)
# print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
# print(next(bookmark))   # Nothing left! Raises StopIteration

# for songs--using list
songs=["song1","song2","song3"]
play=iter(songs)
print(next(play))
print(next(play))
print(next(play))

# Railway reservation-checks passengers names
ticket=["prasanna","hema","madhuri"]
check=iter(ticket)
print(next(check))
print(next(check))
print(next(check))

# bank queue
people=["mahi","rukku"]
counter=iter(people)
print(next(counter))
print(next(counter))
# print(next(counter))   - its rises an error


# otp--using string
otp="9959"
digits=iter(otp)
print(next(digits))
print(next(digits))
print(next(digits))
print(next(digits))
# str
pet="puppy"
word=iter(pet)
print(next(word))
print(next(word))
print(next(word))
print(next(word))
print(next(word))


# days of the week--using tuple
days=("monday","tuesday","wednesday","thursday")
week=iter(days)
print(next(week))
print(next(week))
print(next(week))
print(next(week))
# months
months=("jan","feb","mar")
month=iter(months)
print(next(month))
print(next(month))
print(next(month))


# visitors--using set
visitors={"hema","prasanna","madhuri"}
person=iter(visitors)
print(next(person))
print(next(person))
print(next(person))
for person in visitors:
    print("welcome",person)
# shopping gift
customers={"rukmini","mahi","harshitha"}
caller=iter(customers)
print(next(caller))
print(next(caller))
print(next(caller))


# food menu--using dict
menu={"dosa":50,"idly":40,"puri":50}
food=iter(menu)
print(next(food))
print(next(food))
print(next(food))
for items, price in menu.items():
    print(items,price)
# marks
names={"prasanna":"improve practice","hema":"good","madhuri":"lagging in coding"}
marks=iter(names)
print(next(marks))
print(next(marks))
print(next(marks))
for name,mark in names.items():
    print(name,mark)


names = iter(["Ravi", "Priya", "Lakshmi"])
marks = iter([85, 90, 95])
result = zip(names, marks)
for name, mark in result:
    print(name, mark)


students = ["Ravi", "Sita", "Kiran"]
for roll, name in enumerate(students, 1):
    print(roll, name)

marks = [40, 55, 70]
new_marks = list(map(lambda m: m + 5, marks))
print(new_marks)      

marks = [20, 55, 30, 70]
passed = list(filter(lambda m: m >= 35, marks))
print(passed)