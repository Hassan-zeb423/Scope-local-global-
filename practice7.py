def outer():
    count = 0
    return count
def inner(count):
    count = count+1 
    print(count) 
inner(outer())