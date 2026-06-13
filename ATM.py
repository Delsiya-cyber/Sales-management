def withdraw_amount(a,b):
    c=a-b
    return c
a=int(input("Enter the account balance amount="))
b=int(input("Enter the withdrawal amount="))
if(b<=a):
    print("The balance amount is available")
    d=withdraw_amount(a,b)
    print(d)
else:
    print("Insufficient amount")


