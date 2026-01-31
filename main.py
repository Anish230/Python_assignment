import os
#------------Anish part for admin----------------------------------------------------------------------------------------------
def admin():
    while True:
        select=int(input("1. ADD & REMOVE Iteam \n2. Update Stock & Price\n3. Stock Report\n4. Exit\nUse Number to select: "))
        if select == 1: # menu for admin
            selectand = int(input("1.Add\n2.Remove\n"))
            if selectand == 1: # menu for 1st add and remove
                iteam_n = str(input("Enter the name of the iteam to add\n"))
                iteam_p = str(input("Ether the price of the iteam\n"))
                iteam_s = str(input("Ether the stock amount\n"))
                with open("inventory.txt","a") as inventory: # this open in append mode to add iteam
                    inventory.write(f"{iteam_n},{iteam_p},{iteam_s}\n")
                print("Iteam is added")
            elif selectand == 2:
                remove_iteam =str(input("Enter the name of the iteam to remove\n"))
                # Read all iteam
                remove = []
                with open("inventory","r") as inventory:
                    remove = inventory.readlines()
                found = False # use to know it iteam is in the inventory
                with open("inventory","w") as inventory:
                    for line in remove:
                        clean_line = line.strip()
                        if clean_line: # ignore empty lines
                            name = clean_line.split(",")[0]
                            if name.lower() != remove_iteam.lower():
                                inventory.write(line)
                            else:
                                found = True
                if found:
                    print("Iteam remove")
                else:
                    print("Iteam not found")
        elif select == 2: # to update stock and price
            select_usp =int(input("1.Update Stock\n2. Update Price\n"))
            if select_usp == 1: # update stock
                target_name = input("Enter the name of the iteam for stock update\n")
                with open("inventory.txt","r") as inventory:
                    iteam_list = inventory.readlines()
                
                found = False
                with open("inventory.txt","w") as inventory:
                    for line in iteam_list: # check every line in iteam_list with is inventory.txt
                        clean_line = line.strip() # remove space 
                        if not clean_line: # remove empty line 
                            continue
                        parts = clean_line.split(",") # it make it so then a "," come it create a array  
                        name = parts[0] 
                        price = parts[1] if len(parts) > 1 else "" # if there is no value it make so code runs and a value will be assinge later
                        stock = parts[2] if len(parts) > 2 else ""

                        if name.lower() == target_name.lower():
                            found = True
                            new_stock = input(f"Enter new stock amount (leave blank to keep '{stock}): \n")
                            if not new_stock:
                                new_stock = stock
                            inventory.write(f"{name},{price},{new_stock}\n") 
                        else:
                            inventory.write(line)
                if found:
                    print("Stock Updated!!!!!!")
                else:
                    print("Iteam not found")
            elif select_usp == 2: # update price
                target_name = input("Enter the name of the iteam for price update\n")
                with open("inventory.txt","r") as inventory:
                    iteam_list = inventory.readlines()
                
                found = False
                with open("inventory.txt","w") as inventory:
                    for line in iteam_list:
                        clean_line = line.strip()
                        if not clean_line:
                            continue
                        parts = clean_line.split(",")
                        name = parts[0]
                        price = parts[1] if len(parts) > 1 else ""
                        stock = parts[2] if len(parts) > 2 else ""

                        if name.lower() == target_name.lower():
                            found = True
                            new_price = input(f"Enter new Price (leave blank to keep '{price}): \n")
                            if not new_price:
                                new_price = price
                            inventory.write(f"{name},{new_price},{stock}\n")
                        else:
                            inventory.write(line)
                if found:
                    print("Stock Updated!!!!!!")
                else:
                    print("Iteam not found")






                
                
        

#-----------------------------------------------------------------------------------------------------------


if os.path.exists("inventory.txt") and os.path.exists("sale.txt") and os.path.exists("payment.txt") and os.path.exists("suppliers.txt"):
    print("all file are good")
else:
    print("oo!! no file or some are not there, Creating new one")
    i = open("inventory.txt","x")
    s = open("sale.txt","x")
    p = open("payment.txt","x")
    su = open("suppliers.txt","x")
    i.close()
    s.close()
    p.close()
    su.close()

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