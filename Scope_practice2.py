# y="global" outside, function prints y without reassigning

y = "global"

def func():

    print(y)

func()