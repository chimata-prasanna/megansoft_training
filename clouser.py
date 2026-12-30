def make_greeter(greeting_word):      # Outer function (packs the lunchbox)
    def say_hi(name):                 # Inner function (carries the lunchbox)
        print(f"{greeting_word}, {name}!")
    return say_hi                     # Returns the inner function
 
morning_hi = make_greeter("Good morning")
evening_hi = make_greeter("Good evening")
 
morning_hi("Prasanna")   # Good morning, Prasanna!
evening_hi("Harshitha")  # Good evening, Harshitha!



def student(name):
    def details():
        print("Student name:", name)
    return details
s1 = student("Ravi")
s2 = student("Priya")
s1()
s2()

def recharge(amount):
    def balance():
        print("Recharge amount:", amount)
    return balance
mobile = recharge(299)
mobile()


def movie_ticket(movie):
    def booking():
        print("Booked movie:", movie)
    return booking
ticket = movie_ticket("OG")
ticket()