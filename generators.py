# def make_numbers():
#     print("  [Step A] Function woke up! Preparing 1...")
#     yield 1
 
#     print("  [Step B] Function resumed! Preparing 2...")
#     yield 2
 
#     print("  [Step C] Function resumed! Preparing 3...")
#     yield 3
 
#     print("  [Step D] No more yields left!")
 
# # 1. Calling the function does NOT run a single line inside it!
# gen = make_numbers()
# print("Generator created:", gen)
 
# # 2. First next() -> runs until the FIRST yield, then FREEZES
# print("Got:", next(gen))
 
# # 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES
# print("Got:", next(gen))
 
# # 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES
# print("Got:", next(gen))


def numbers():
    yield 10
    yield 20
    yield 30
    yield 40
result = numbers()
print(next(result))
print(next(result))
print(next(result))
print(next(result))


def passengers():
    yield "hema"
    yield "Priya"
    yield "Lakshmi"
    yield "madhuri"
details = passengers()
print("Passenger:", next(details))
print("Passenger:", next(details))
print("Passenger:", next(details))
print("Passenger:", next(details))


def token_machine():
    token = 1
    while True:
        yield token
        token += 1
machine = token_machine()
print(next(machine))   
print(next(machine))   
print(next(machine))   


def playlist():
    yield "Song 1"
    yield "Song 2"
    yield "Song 3"
for song in playlist():
    print("Playing", song)