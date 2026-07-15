# C: def outer() with n=5, def inner() inside that prints n

def outer():

    n = 5 

    def inner():

        print(n)
    
    inner()

outer()