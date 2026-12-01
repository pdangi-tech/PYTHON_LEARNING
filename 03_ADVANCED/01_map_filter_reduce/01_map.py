#1. using map:

nums = [1,2,3,4,5] # interable -list 

# write a function that returns square 

def square(x):
    return x*x

# map(function , iterable)

result = map(square,nums)
print(list(result))


#2 . Another example of map:(add 7 to each numbers in a list)

ages = [29,50,12,34,55,76]

def add(a):
    return a + 7

result1 = map(add,ages)
print(type(result1))
print(list(result1))


#3. Another example:

prices = [1200,3400,4500,5000,6000,8000]

def percentage_amount(x):
    return x*0.1

amount = map(percentage_amount,prices)
print(list(amount))

def remaining_amount(y):
    return y*0.9
amount1 =map(remaining_amount,prices)
print(list(amount1))



#4. Another example using map:

names = ["ram","shyam","hari","sita"]

def make_capital(x):
    return x.upper()

result_names = map(make_capital,names)
print(list(result_names))

    # Direct method:

result_names1 = map(str.upper,names)
print(list(result_names1))


#5. Use of Built in Function:

names1 = ['ram','ankit','hari','sita']

result_1 = map(len,names)  # Here "len" is a built-in functions.
print(list(result_1))



#6. multiple numbers take input at once time:

nums1 = input('Enter a number: ').split()
result2 = map(int,nums1)

print(list(result2))

    #Direct method:

result3 = list(map(int,input("Enter a number: ").split()))
print(result3)


