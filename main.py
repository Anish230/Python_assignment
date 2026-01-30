#-----------------------------------------------------------------------------------------------------------
user_n = str(input("Enter your Username: "))
max_attempts = 3
attempt = 0

if user_n == "admin" or user_n == "Admin":
    while attempt < max_attempts:
        if str(input("Enter your Password: ")) == "admin123":
            #------ admin()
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