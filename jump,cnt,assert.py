"""
marks = 80
assert marks <=100,"good"
print("marks :",marks)
"""
"""
marks = 180
assert marks <=100,"extraodinary"
print("marks :",marks)
"""

"""
temp = 45
assert temp < 50,"feeling so hot" #it executes if the condition fails
print("Normal")
"""
"""
balance = 5000
withdraw = 7000
assert withdraw<=balance ,"no balance"
balance = balance-withdraw
print("remaining balance",balance)
"""
"""
balance = 5000
withdraw = 2000
assert withdraw<=balance ,"no balance"
balance = balance-withdraw
print("remaining balance",balance)
"""
"""
#factoiral of a number
n=int(input("enter n: "))
fact = 1
for i in range(1,n+1):
    fact = fact*i
    print(fact)# inside loops gives every iteraction result
print(f"factorial of {n} is ",fact)#gives overall results
"""

marks = [85,72,110,64]
total = 0
for i in marks:
    if i<0 or i>100:
        continue
    print(i)
    total += i
print("total",total)
