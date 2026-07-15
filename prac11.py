n = [1,2,3]

def outer():
    def inner():
        print(len(n))
    inner()
outer()