#26/08/2026
#W.A.P tp input Employess name, designation , department , basic calculate 10% tax nd net salary and print payslip ?
'''
name = input("Enter the name : ")
desi = input(" Enter the designation : ")
Dept = input("Enter the department : ")
Bc = int(input ("Enetr the Basic calculate : "))
tax = Bc * 10/100
Netsalary = Bc - tax
print("<------paySlip----->")
print("Employes Name : ", name)
print("Designation : ", desi)
print("Department : ", Dept)
print("Basic calculate : ", Bc)
print("tax", tax)
print("net Salary : ", Netsalary)
'''
# W.A.P tp input Employess name, designation , department , basic pay 10% tax on basic pay if basic is greater than 20k otherwise
# tax should be 5% nd net salary and print payslip ?
#loop 
name = input ("Enter the name : ")
desi = input("enter the desi : ")
dept = input("enter the dept : ")
Bc = int(input("Enter the Bc : "))
if Bc >= 20000:
 tax = Bc * 10/100
else:
 tax = Bc * 5/100
Netsalary = Bc - tax

print ("<------PaySlip------->")
print ("Employes name : ", name)
print ("Designation : ",desi)
print ("department : ",dept)
print("Basic pay : ", Bc)
print("tax : ",tax)
print("Net salary : ",Netsalary)
