saved_pin = 1234
balance = 5000

entered_pin = int(input("Enter your 4-digit PIN: "))

if entered_pin == saved_pin:
    print("PIN Verified! Welcome.")
    amount = int(input("Enter withdrawal amount: "))
    
    if amount <= balance:
        print("Transaction Successful!")
        balance = balance - amount
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance!")
else:
    print("Wrong PIN! Access Denied.")
