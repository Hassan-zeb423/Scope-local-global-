n = "Global"
def outer():
    n = "Enclosing"
    def inner():
        n = "Local"
        print(n)
    inner()
outer()