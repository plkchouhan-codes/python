#Palindrome Number
no = int(input("Enter some number :"))
tmp = no  
rev = 0
while no > 0:
    rev = (rev * 10) + (no % 10)
    no = no // 10

if tmp == rev:
    print("Palindrome")
else:
    print("NOt palindrome")

print(rev)

