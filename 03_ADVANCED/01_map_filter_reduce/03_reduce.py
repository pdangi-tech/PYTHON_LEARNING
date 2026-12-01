#1. using "reduce"

from functools import reduce

nums = [1,2,3,4,5,6,7,8,9,10]

def add (a,b): # add all list number.
    return a+b

result = reduce(add , nums)
print(f"added: {result}")

def multi(a,b): # multiply all list number.
    return a*b

result0 = reduce(multi,nums)
print(f"multiple: {result0}")


#2. another example of reduce:


nums1 = [1,2,3,4,5,6,7,8,9,10]

def max_number(a,b):
    if a>b:
        return a 
    return b

maximum_num = reduce(max_number,nums1)
print(f"maximum_number:{maximum_num}")

def mini_num(a,b):
    if a < b:
        return a
    return b

mini_numb = reduce(mini_num,nums1)
print(f"Minimum number: {mini_numb}")


