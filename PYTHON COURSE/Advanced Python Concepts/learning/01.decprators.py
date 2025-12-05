def decorator(function):
    def wrapper():
        print("I am gong to execute a function ....")
        function()
        print("i have executed this function....")
    return wrapper
@decorator
def say_hello():
    print("Good job ,Oh wait, we just have to do more!!!!")

say_hello()
'''f=decorator(say_hello)    
f()   '''