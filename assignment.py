balance=10000
card_no=807545
pin=2467
while True:
    print("ATM")
    print("Select The Option")
    print("""
         1.Check Balance
         2.Deposit Money
         3.Withdraw Money
         4.Exit""")
    option=int(input("Enter Your Option : "))
    if option==1 :
        print("Balance : ",balance)
    elif option==2:
        deposit=int(input("Enter deposit amount : "))
        print("Your new balance is : ",balance+deposit)
    elif option==3:
        num_1=int(input("Enter the pin : "))
        if num_1==pin:
            withdraw=int(input("Enter the amount to withdraw : "))
            if withdraw<balance:
                print("Withdrawal Successfull")
                print("Your remaining balance is : ",balance-withdraw)
            else:
                print("You dont have enough balance")
        else:
            print("Wrong pin!")
    elif option==4:
        print("THANK YOU")
    
