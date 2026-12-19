# 26/08/2026
#  Student Grade card (marksheet ) ,name, roll.no. , maths, phy, che, eng, calculate total percentage print grade card?
'''
Name = input("Enter student name : ")
Rollno  = input ("Enter roll no. : ")
maths = int(input("Enter maths marks : "))
phy = int(input( "Enter phy marks : "))
che = int(input("Enput che marks : "))
eng = int(input("Enter eng marks : "))
Total = (maths + phy + che + eng )/4
print ("<------MARKSHEET------>")
print("Student Nmae : ", Name)
print (" rollno. : ",Rollno)
print("Student maths marks : ", maths)
print("Student phy marks : ", phy)
print("Student che marks : ", che)
print("Student eng marks : ", eng)
print("Total : ", Total)
'''
#Student Grade card (marksheet ) ,name, roll.no. , maths, phy, che, eng, calculate total percentage print grade card and
#result A,B,C or D grade?
Name = input("Enter student name : ")
Rollno  = input ("Enter roll no. : ")
maths = float(input("Enter maths marks : "))
phy = float(input( "Enter phy marks : "))
che = float(input("Enput che marks : "))
eng = float(input("Enter eng marks : "))
Total = (maths + phy + che + eng )/4

if Total >= 80:
    Grade = 'A'
elif Total>=60 :
    Grade = 'B'
elif Total >= 40:
    Grade = 'C'
else:
    Grade ='D'

print ("<------MARKSHEET------>")
print("Student Name : ", Name)
print (" rollno. : ",Rollno)
print("Student maths marks : ", maths)
print("Student phy marks : ", phy)
print("Student che marks : ", che)
print("Student eng marks : ", eng)
print("Total : ", Total)
print ("Grade : ", Grade)