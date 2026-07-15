# Write a function that uses global to track how many times it's been called
count = 0

def increment():

    global count

    count += 1

    print(count)

increment()
increment()
increment()
