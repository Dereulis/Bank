# Welcome + Standard current balance + menu
def main():
    n = 0
    balance = 200
    print("Welcome to my bank")
    print("Your current balance is: $",balance, sep="")
    print("\n" * 2)
    while n != 5: 
        try:
            n = int(input("Select your option: \n1 - Check balance \n2 - Deposit \n3 - Withdraw \n4 - Transaction history \n5 - Exit\n"))
            match n:
                case 1:
                    checkBalance(balance)
                case 2:
                    ad = deposit()
                    balance += ad
                case 3:
                    w = withdraw(balance)
                    balance -= w
                # 5 - Exit
                case 5:
                    print("End of operation")
        except ValueError:
            continue


# 1 - Create Function Check balance
def checkBalance(n):
    print("Your current balance is: $", n, sep="")

# 2 - Create Function Deposit
def deposit():
    while True:
        try:
            ad = float(input("How much do you want to deposit ?\n$"))
        except ValueError:
            print("Please digit a number")
        try:
            if ad <= 0:
                print("Digit a value greater than 0")
            else:
                break
        except UnboundLocalError:
            continue
    return ad

# 3 - Create Function Withdraw
def withdraw(b):
    while True:
        try:
            wd = float(input("How much do you want to withdraw?\n$"))
        except ValueError:
            print("Please digit a number")
        try:
            if wd <= 0:
                print("Please digit a value greater than 0")
        except UnboundLocalError:
            continue
        if wd > b:
            print("You cannot with draw more than your balance\nWhich is: $",b,sep="")
        else:
            return wd

# 4 - Create Function Transaction history

main()