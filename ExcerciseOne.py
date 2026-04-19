# ✅ 1. Output Prediction (Tricky Types)
x = 5
y = "5"
print(x + int(y) * 2)  
# int(y) → converts "5" to 5
# 5 * 2 = 10
# x + 10 = 5 + 10 = 15
#Output: 15

#✅ 2. Variable Mutation Logic
x = 10
y = x      # y = 10
x = x + 5  # x = 15
y = y * 2  # y = 20
print(x, y)
"""
Output: 15 20
Why different?
Because y copied the VALUE of x, not the variable itself.
"""
#✅ 3. Unpacking Challenge
data = ["Python ", 3, 8.5]
a, b, c = data
print(a * b)
# "Python" * 3 → repeats string
"""
Output: Python Python Python
=> Strings can be multiplied by integers.
"""
#✅ 4. Fix the Error (Type Problem)
x = 10
y = "20"
# print(x + y)  # TypeError
print(x + int(y))  # 10 + 20 = 30

#✅ 5. Global Variable Trap
x = "Hello"
def change():
    x = "World"  # local variable
change()
print(x) # Hello
"""
Output: Hello
Why?
Because x inside function is LOCAL
"""
# solution 
x = "Hello"
def change():
    global x
    x = "World"
change()
print(x)  # World

#✅ 6. Complex Print Logic
print("Age:", 20 + 5, "Years" + " Old")
#Output : Age: 25 Years Old

#✅ 7. Multi Assignment Logic
x = y = z = 10
x += 5   # x = 15
y *= 2   # y = 20
z -= 3   # z = 7
print(x, y, z)
#Output: 15 20 7

#✅ 8. Case-Sensitive Bug
age = 25
Age = 30
print(age + Age)
#Output: 55
#Why allowed? : Python is case-sensitive → age ≠ Age

#✅ 9. Unpacking Error Challenge

fruits = ["apple", "banana"]
#x, y, z = fruits
#Solution 
x, y = fruits
#Error: ValueError: not enough values to unpack

#✅ 10. Mixed Operations Logic
x = "3"
y = 2

z = float(x) * y + int(x)
# 3.0 * 2 = 6.0
# 6.0 + 3 = 9.0
print(z)
#Output: 9.0

#✅ 11. Print Without New Line
print("Hello", end="-")
print("World", end="-")
print("Python")
#Output: Hello-World-Python

#✅ 12. Hidden Casting Problem
x = "10"
y = "5"
print(int(x) + int(y) * int(x))
# 5 * 10 = 50
# 10 + 50 = 60
#Output: 60

#✅ 13. Reassign & Track
x = 5
x = x + 2   # 7
x = x * x   # 49
x = x - 3   # 46
print(x)
#Output: 46

#✅ 14. Logical Naming Trick
my_var = 10
myVar = 20
print(my_var + myVar)
#Output: 30
#No error because names are different.
#✅ 15. Advanced Challenge
x, y = 5, 10
x, y = y, x + y
# Step 1: right side evaluated first → (10, 15)
# Step 2: assign → x = 10, y = 15
print(x, y)
#Output: 10 15
#This is simultaneous assignment (tuple unpacking).