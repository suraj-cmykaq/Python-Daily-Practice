n=int(input("enter a number:"))

temp=n
original=n
count=0

while temp>0:
    count+=1
    temp=temp//10
    
total=0

while n>0:
    digit=n%10
    total=total+digit**count
    n=n//10
    
if total==original:
    print("armstrong number")
else:
    print("not armstrong number")
    