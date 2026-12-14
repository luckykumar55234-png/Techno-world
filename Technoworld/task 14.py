import json
from datetime import datetime

def signup():

    name = input("enter name")
    if name.isalpha():
        print("valid name")
    else:
        print("Invalid name")
        return
    age = int(input("enter age"))
    if age >=18:
        print("valid age")
    else:
        print("Invalid age")
        return
    email = input("enter email")
    if "@" in email and "." in email:
        print("valid email")
    else:
        print("Invalid email")
        return
    password = input("enter password")
    if len(password) >6:
        print("valid password")
    else:
        print("password must be 6 characters")
        return

             
    data = {
            "name":name,
            "age": age,
            "email":email,
            "password":password,
            "date": datetime.now().strftime("%d-%m-%y %H:%M%S")
        }


    with open("Data.json","w") as file:
            json.dump(data,file,indent=4)

            print("Signup Successfully")



def login():

    email = input("enter email")
    password = input("enter password")

    with open("data.json","r") as file:
        data = json.load(file)

        if email == data["email"] and password == data["password"]:
            print("Login Successfully")
        else:
            print("Invalid email or password")


def search():
    name = input("enter name")

    with open("data.json","r") as file:
        data = json.load(file)

    if name == data["name"]:
        print(data)
    else:
        print("Name not Found")


def manu():

    while True:

        print("1.Signup")
        print("2.Login")
        print("3,Search")
        print("4.Exite")

        choice = input("enter chocie ")

        if choice == "1":
            signup()

        elif choice ==  "2":
            login()

        elif choice ==  "3":
            search()

        elif choice ==  "4":
            print("Thank you")
            break
        print("Invalid Choice")


manu()




    
        
            
            





    

    
 

   