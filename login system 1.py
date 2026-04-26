correct_username = "admin"
correct_password = "1234"
while True: #infinity loop
    print("\n1.  LOGIN\n2. RESET PASSWORD\n3. EXIT")
    choice=input("enter your choice : ")

    if choice == '1' :
        username = input("enter ur username :")
        password = input ("enter ur password:")
        if username == correct_username and  password == correct_password:
            print("login succesful")
        else:
            print("wrong credentials")
    
    elif choice== '2':
        username = input("enter your username")
        if username==correct_username:
            new_password = input("enter your new password")
            confirm_password= input("re enter ur password")
            if new_password==confirm_password:
                correct_password=new_password
                print("password succesfullly updated")
            else:
                print("password doesn't match")
        else:
            print("user doesn't exist")
    elif choice == '3':
        print("exiting the progress")
        break
    else:
        print("invalid choice")
