#27/08/2026
# input three values and print the greatest one?
a = int(input("Enter the a value : "))
b = int(input("Enter the b value : "))
c = int(input("Enter the c value : "))
if a>=b and a>=c:
    GV = a
elif b>=c and b>=a:
    GV = b
else:
    GV = c
print("<----Greatest value----->")
print("Greatest value : ",GV)