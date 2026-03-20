x=5
y=type(x)
if y is int:
    print("true")

else:
    print("false")

x=5.5
y=type(x)
if y is not float:
    print("true")

else:
    print("false")

x=20
y=20
if x is y:
    print("x and y same IDENTITY")

y=30
if x is not y:
    print("x and y have DIFFERENT identity")                  