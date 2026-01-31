def admin():
    while True:
        select=int(input("1. ADD & REMOVE Iteam \n2. Update Stock & Price\n3. Stock Report\n4. Exit\nUse Number to select: "))
        if select == 1:
            sajdnasj

        
















#-----------------------------------------------------------------------------------------------------------
import os

if os.path.isfile("inventory.txt") and os.path.isfile("sale.txt") and os.path.isfile("payment.txt") and os.path.isfile("suppliers.txt"):
    print("all file are good")
else:
    print("oo!! no file or some are not there, Creating new one")
    i = open("inventory.txt","w")
    s = open("sale.txt","w")
    p = open("payment.txt","w")
    su = open("supplier.txt","w")
    i.close
    s.close
    p.close
    su.close

user_n = str(input("Enter your Username: "))
max_attempts = 3
attempt = 0

if user_n == "admin" or user_n == "Admin":
    while attempt < max_attempts:
        if str(input("Enter your Password: ")) == "admin123":
            admin()
            print("pha")
            break
        else:
            attempt += 1
            if attempt < max_attempts:
                print(f"Wrong password. Try again ({max_attempts - attempt} attempts left)")
            else:
                print("Maximum attempts exceeded")
                
elif user_n == "cashire" or user_n == "Cashire":
    while attempt < max_attempts:
        if str(input("Enter your Password: ")) == "cashir123":
            #------- cashire()
            print("phc")
            break
        else:
            attempt += 1
            if attempt < max_attempts:
                print(f"Wrong password. Try again ({max_attempts - attempt} attempts left)")
            else:
                print("Maximum attempts exceeded")
                
elif user_n == "accountant" or user_n == "Accountant":
    while attempt < max_attempts:
        if str(input("Enter your Password: ")) == "accountant123":
            #-------- accountant()
            print("phacc")
            break
        else:
            attempt += 1
            if attempt < max_attempts:
                print(f"Wrong password. Try again ({max_attempts - attempt} attempts left)")
            else:
                print("Maximum attempts exceeded")
                
elif user_n == "Stock Manager" or user_n == "stock manager":
    while attempt < max_attempts:
        if str(input("Enter your Password: ")) == "stock manager123":
            #-------- stock_manager()
            print("pham")
            break
        else:
            attempt += 1
            if attempt < max_attempts:
                print(f"Wrong password. Try again ({max_attempts - attempt} attempts left)")
            else:
                print("Maximum attempts exceeded")
else:
    print("Enter correct username")