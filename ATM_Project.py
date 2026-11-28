balance = 10000
pin = 8725
a = 1
while a <= 3:
    print("\tWelcome to HDFC ATM")
    pin1 = int(input("Enter your pin"))
    if pin1 == pin:

        print("*" * 50)
        print("1. Cash Withdraw\t2.Balance Enquiry\n3.Pin Change\t\t4. Deposite\n5.Exit")
        print()

        ch = int(input("ENTER YOUR CHOICE FROM ABOVE:"))
        match (ch):
            case 1:
                amount = int(input("Enter your ammount to withdraw:"))
                if amount > balance:
                    print("Insufficient Balance")
                else:
                    balance -= amount
                    print("Your remaining balance is", balance)
            case 2:
                print(f"Your current balance is INR {balance}")
            case 3:
                i = 1
                while i <= 3:
                    old_pin = int(input("Enter your old pin:"))
                    if old_pin == pin:
                        new_pin = int(input("Enter your new pin:"))
                        pin = new_pin
                        print("Your pin is successfully changed")
                        break
                    else:
                        print("Your Old pin is incorrect!")
                        i += 1
                else:
                    print("LIMIT EXCEEDED")
                    break

            case 4:
                a = True
                while a:
                    dep_amount = int(input("Enter your amount to be deposited:"))
                    if dep_amount <= 0:
                        print("Incorrect amount!!")
                    else:
                        balance = dep_amount + balance
                        print(f"Your Current Balance is {balance}")

                        print("Thank you for using HDFC ATM")
                        a = False
                else:
                    break

            case 5:
                print("Thank you for using HDFC ATM")
                print("Please visit again!")
                break

    else:
        print("InCorrect Pin")
    a += 1

else:
    print("You have reached the max number of attempt!!")
    print("You can try using your ATM after 24 hours")