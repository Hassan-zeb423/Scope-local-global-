x = "Globle"

def outer():

    x = "Enclosing"

    def inner():

        x = "Local"
          
        print(x)
    inner ()
outer()
