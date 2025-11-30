class animal:
    def __init__(self):
        print("Constructor called")

    def __del__(self):
        print("Destructor called")

def createobj():
    print("I am the inside of obj")
    ob = animal()
    print("a object called")
    return ob

print("I am outside of everything")
ob = createobj()
print("this is the end of the code")
