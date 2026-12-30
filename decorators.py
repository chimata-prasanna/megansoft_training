# @add_baner
# def greet():
#     print("Hello, team!")
# # The wrapper (decorator)
def add_banner(original_func):
    def wrapper():
        print("***** START *****")
        original_func()          # Runs greet()
        print("***** END *****")
    return wrapper
@add_banner
def greet():
    print("Hello, team!")
# The wrapper (decorator) 
# Manually wrap greet
# greet = add_banner(greet)
greet()


#  we can use decorator
def decorator(func):
    def inner():
        print("x"*20)
        func()
        print("y"*20)
    return inner
@decorator
def msg():
    print("hii,hello")
msg()
#  here we can 2 decorators at a time also
def decorator_x(func):
    def inner():
        print("x"*20)
        func()
        print("x"*20)
    return inner
def decorator_y(func):
    def inner():
        print("y"*20)
        func()
        print("y"*20)
    return inner
@decorator_y
@decorator_x
def msg():
    print("hii,hello")
msg()

#  Shopping
def thankyou(action):
    def inner():
        action()
        print("Thankyou for shopping")
    return inner
@thankyou
def buy():
    print("you brought shoes")
buy()

# Food Delivery
def delivery(func):
    def inner():
        print("you opend the app")
        func()
        print("your order is on the way")
    return inner
@delivery
def order_food():
    print("you orderd pizza")
order_food()

# ATM cash withdraw
pin="1234"
def card_check(func):
    def inner():
        print("card inserted")
        func()
        print("please take your card")
    return inner
def pin_check(fun):
    def inner():
        if pin=="1234":
            print("PIN verified")
            fun()
            print("transaction completed")
        else:
            print("wrong pin")
    return inner
@card_check
@pin_check
def withdraw():
    print("collect your cash")
withdraw()
        
# online food order
restuarent="open"
def app_check(func):
    def inner():
        print("App opened")
        func()
        print("App closed")
    return inner
def restuarent_check(func):
    def inner():
        if restuarent=="open":
            print("run the order")
            func()
            print("order on the way")
        else:
            print("resturarent is closed")
    return inner
@app_check
@restuarent_check
def order_food():
    print("you orderd a burger")
order_food()

# login profile
logged_in=False
def login_check(func):
    def inner():
        if logged_in:
            print("view profile")
            func()
        else:
            print("please log in")
    return inner
@login_check
def  view_profile():
    print("name:Ravi")
view_profile()