def deco_example(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

#syntax is like greet = decorator(greet).decorator calls other functions wrapper (user defined) and call greet
@deco_example
def greet():
    print("Hello World")

greet()

def changecase(func):
    def myinner():
        return func().upper()
    return myinner


@changecase
def myfunction():
    return "Hello World"

@changecase
def otherfunct():
    return "bye bye"

print(myfunction())
print(otherfunct())