def get(func):
    def wrapper():
        print(f"Calling function: {func.__name__}")
        func()
        print(f"Finished: {func.__name__}")
    return wrapper

def say_hi():
    print("Hi!")

@log
def say_bye():
    print("Bye!")

say_hi()
say_bye()
