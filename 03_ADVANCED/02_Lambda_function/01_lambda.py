# lambda arguments: expression
# parameters : return value

#1. Basic example using lambda:

add = lambda a,b:a+b
sub = lambda a,b : a - b
multiple = lambda a,b : a * b
divide = lambda a,b : a / b

print(f"Add: {add(2,3)}")
print(f"sub: {sub(800,123)}")
print(f"multiple:{multiple(34,90)}")
print(f"divide: {divide(45980,6)}")


#2. Lambda with Conditional Expression

#i. odd or even using lambda:

check_nums = lambda x: "even" if x %2 ==0 else "odd"
print(check_nums(3))
print(check_nums(4))


#ii. pass or fail using lambda:

check_pass_or_fail = lambda x: "pass" if x >=40 else "fail"
print(check_pass_or_fail(12))

#3. sorting complex Data

students = [
    ("Hari", 80),
    ("Shyam", 95),
    ("Ram", 70)
]

students.sort(key = lambda student: student[1])
print(students)

# Decsending

students.sort(key = lambda student: student[1], reverse = True)
print(students)


#4.  using a key help and sorting according to length of letters using a len.


names = ["banana","kiwi","apple"] 

names.sort(key = len)
print(names)


#5. Lambda with map():

nums = [1,2,3,4,5,6,7]

result = map(lambda x: x *x , nums)
print(list(result))


result1 = map(lambda x : x +10 , nums) 
print(list(result1))