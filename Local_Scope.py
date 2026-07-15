# local scope - varaible inside the function and access only inside that function
def outer():
    x = "Local Var"
    print(x)
outer()