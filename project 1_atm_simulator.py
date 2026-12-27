balance =10000
correct_pin= 12345

user_pin = int(input("Enter your pin : "))

if user_pin ==correct_pin:
    print("......welcome....... \n")
    print("1.check balance")
    print("2.withdraw money")
    print("3.deposit money ")

    choice= int (input("enter your choice : "))

    if choice==1:
        print("your current balance is :", balance)

    elif choice==2:
        amount = float(input("enter withdrawal amount: "))

        if amount > balance:
            print("insufficient balance")
        elif amount <=0:
            print("please enter a valid amount.")
        else:
            balance -= amount
            print("withdrawal successful.")
            print("remaining balance :", balance)

    elif choice==3:
        amount = float(input("enter deposit amount :"))

        if amount <=0:
            print("enter valid amount. ")

        else:
            balance += amount
            print("deposit successful. ")
            print("update balance:", balance)
    else:
        print("invalid chice.")
else:
    print("incorrect pin! please try again.")
