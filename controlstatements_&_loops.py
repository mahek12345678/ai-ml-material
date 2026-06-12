#CONDITIONAL STATEMENTS:
#nested if
x=10
if(x>5):
    print("x is greater than five")
    if(x%2==0):
        print("x is even")

#if-else
y=2
if(y>5):
    print("y is greater than 5")
else:
    print("y is less than 5")

#nested if-else
if(y>0):
    print("y is positive")
    if(y%2==0):
        print("y is even")
    else:
        print("y is odd")
else:
    print("y is negative")

#LOOPS:
#for loop- used to iterate over a sequence
for i in range(1,6):
    print(i)

#while loop- iterate until a condition becomes false
a=1
while a<5:
    print(a)
    a=a+1
print("done")
