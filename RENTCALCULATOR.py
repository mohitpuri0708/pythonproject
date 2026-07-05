## input from the user 
# total rent 
# total food order 
# electricity unit spend 
# charge per unit

# output
#total amount you pay 
print("<<<<<<<<-------- Program For RENT caculation --------->>>>>>")

rent = int(input("Enter your rent hostel/flat = "))
food = int(input("enter your monthly food expenses = "))
electricity = int(input("Ener your electricity unit = "))
charge = int(input("what is the charge of your elctricity /unit = "))
#personal_expenses = int(input("Enter your prsonal expenses : "))
mislinous_exp = int(input("Do you have any other expenses???? = "))
person = int(input("Enter the no. of person living in room /flat ="))

total_bill = electricity * charge

output = (food+ rent+total_bill+ mislinous_exp)/person

print("Each person will pay : " , output)
