"runs until condition satisfies"
"""
i=1
while i<=5:
    print(i)
    i+=1
"""
"""
#tables with for loop
n=int(input())
for i in range(1,11):
    print(n,"x",i,"=",n*i)
"""
"""
#tables with while loop
n=int(input())
i=1
while i<=10:
    print(n,"x",i,"=",n*i)
    i=i+1
"""
"""
n=int(input())
i=0
while i<=n+1:
    i+=1
    if i==3:
        continue
    print(i)
"""
"""
i=0
while i<=10:
    i+=1
    if i>4:
        break
    print(i)
"""
"""
i=1
while i<=5:
    print(i)
    i+=1
else:
    print("loop completed")


i=1
while i<=5:
    i+=1
    print(i)
else:
    print("loop completed")
"""
"""
i=1
while i<=5:
    i+=1
    if i==4:
        break
    print(i)
else:
    print("loop completed")
"""
"""
i=1
while i<=5:
    i+=1
    if i==4:
        continue
    print(i)
else:
    print("loop completed")
"""
"""
password =1234
attempt = 1
while attempt<=3:
    n=int(input("enter password"))
    if n== 1234:
        print("successful")
        break
    else:
        print("incorrect")
    attempt = attempt+1
else:
    print("locked")
"""


