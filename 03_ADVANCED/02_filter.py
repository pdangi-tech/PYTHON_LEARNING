#1 . using a filter with example:

marks = [34,44,65,12,30,39,90,78,40]

def failed(x):
    return x < 40

result = filter(failed,marks)
print(f"Failed_student_marks: {list(result)}")

def passed(x):
    return x >= 40

result1 = filter(passed,marks)
print(f"Passed_student_marks: {list(result1)}")


#2 . Another example of filter:

nums = [1,2,3,4,5,6,7,8,9,10,11,12,11,12,131,14,15]

def even(x):
    return x % 2 ==0

result2 = filter(even,nums)
print(f"List of even number: {list(result2)}")

def odd(x):
    return x %2 !=0

result3 = filter(odd,nums)
print(f"list of odd numbers: {list(result3)}")


#3 . Names string with R

names = ["ram","shyam","rita","hari","rita"]

def start_r(x):
    return x.startswith("r")

result4 = filter(start_r,names)
print(list(result4))