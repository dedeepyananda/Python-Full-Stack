#fibonacci series with both for loop and while loop
"""
n=int(input("enter n"))
a,b=0,1
for _ in range(n):
    print(a, end =" ")
    a,b=b,a+b
"""
"""
n=int(input("enter n"))
a,b=0,1
while(n>=0):
    n-=1
    a,b=b,a+b
    print(a, end =" ")
"""
"""
n=int(input("enter the number"))
a=0
b=1
for i in range(n+1):
    print(a,end=" )
    c=a+b
    a=b
    b=c
"""
"""
#Armstrong Number
n=int(input("enter number"))
temp=n
digits=len(str(n))
sum=0
while temp>0:
    digit = temp%10
    sum= sum+digit**digits
    temp = temp//10
if sum==n:
    print("armstrong")
else:
    print("not armstrong")
"""
"""
#perfect number
n=int(input("enter n "))
total=0
for i in range(1,n):
    if n%i==0:
        total+=i
if total==n:
    print("perfect number")
else:
    print("not perfect")
"""
"""
n=int(input())
while n>=0:
    if n%11==0:
        print("palindrome")
    else:
        print("not palindrome")
    n=int(input())
"""
"""
n=int(input())
temp=n
rev=0
while temp>0:
    d=temp%10
    rev=rev*10+d
    temp=temp//10
if rev==n:
    print("palindrome")
else:
    print("not palindrome")
"""
word = input("enter string")
rev=""
for i in word:
    rev = i+rev
if word ==rev:
    print("palindrome")
else:
    print("not palindrome")
