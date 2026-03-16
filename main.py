x = 5
if (type(x) is int):
    print("True")
else:
    print("False")
x= 5.5
if (type(x) is not float):
    print("true")
else:
    print("False")

x = 20
y = 20
if (x is y):
    print("x and y are SAME identity")
y = 30
if (x is not y):
    print("x and y have different identity")