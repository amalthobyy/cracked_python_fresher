def hello(fun):
    def wrapper():
        message = " hello world"
        return  fun(message)
    return wrapper()

@hello
def display(messag):
    return messag
print (display)
       
 