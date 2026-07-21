'''x=int(input())
y=int(input())
try:
    print(x/y)
except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e)
finally:
    print("done")

for i in range(5):
    if i==4:
        break
        print(i)
else:
    print("done")

try:
    a=int(input())
    print(a)
except ValueError as e:
    print(e)
else:
    print("done")

a=int(input())
if a<0:
    raise ValueError("number is negative")
else:
    print(a)

while True:
    try:
        a=int(input())
        print(a)
        break
    except ValueError:
        print("Error:please enter the valid integer")'''

#handle index error while accessing list elements if it is out of range handle it
l=[1,2,3,4,5,6,7,8,9,10]
try:
    print(l[10])
except IndexError as e:
    print(e)