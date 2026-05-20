'''account=100000
card="c"
pwd=1234'''
Balance=100000
while True:
    cardname=input("Insert card")  
    if cardname=='c':
        print("welcome sai charan")
        pwd=int(input("Enter the password"))
        if pwd==1234:
            option=int(input("1.Balance \n 2. with draw"))
            if option==1:
                print("balance is",Balance)
            elif option==2:
                    withdraw=int(input("Enter amount to with draw"))
                    if withdraw<=Balance:
                        Balance=Balance-withdraw
                        print("remaining balance",Balance)
                    else:
                        print("not available")
                        break
            else:
                print("invalid")
                break
        else:
            print("incorrect password")
            break
    else:
        print("Invalid")
        break

