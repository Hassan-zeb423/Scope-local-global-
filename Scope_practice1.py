#A: x=10 outside, x=99 inside function, print both — what prints?
x = 10

def outer ():

    print(x)

    def inner ():

        x = 99
        
        print(x)
    
    inner()

outer()