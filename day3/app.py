# # age=20
# # print(type(age))

# # name = "nibba"
# # def display():
# #     name = "nibbi"
# #     print(name)
# # display()
# # print(name)



# name = "Numa" 
# name = "Rahila"
# def display():
#     name = "Numa"
#     name = "Rahila"
#     print(name)
# display()
# print(name)

# def square(x):
#     return x * x
# print(square(5))


# square = lambda x: x * x
# print(square(2))



# a = 2
# b = 3
# c = a+b
# print("sum of two number:",c)

# large = lambda x,y: x if x > y else y
# print(large(10,20))

# def countdown(n):
#     if n == 0:
#         return
#     print(n)
#     countdown(n-1)
# countdown(5)    


def factorial(n):
    if n == 1:
        return 1
    return n*factorial(n-1)
print(factorial(6))



def power(a,b):
    if b == 0:
        return 1
    return a*power(a,b-1)
print(power(2,3))


  
