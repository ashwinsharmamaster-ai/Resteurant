from database import connect_database
from tabulate import tabulate

db = connect_database()
cursor = db.cursor()

# ADMIN PANEL 

def add_menu(category, name, price):
    # category = input("Enter Category: ")
    # name = input("Enter Product Name: ")
    # price = input("Enter Product Price: ")
    cursor.execute("INSERT INTO menu (category, name, price) VALUE (%s, %s, %s)", (category, name, price))
    db.commit()
    print("Menu Add Successfully")



def edit_menu():
    print("\nEnter New Details if You Want Change else Blank Field\n")
    id = int(input("Enter Id You Want Change Details: "))
    cursor.execute("SELECT * FROM menu WHERE id=%s", (id,))
    rows = cursor.fetchone()
    if not rows:
        print("Menu is Empty !")
        return

    category = input(f"Enter New Category {[rows[1]]}") or rows[1]
    name = input(f"Enter New Name {[rows[2]]}") or rows[2]
    price= float(input(f"Enter NEW Price {[rows[3]]}")) or rows[3]

    cursor.execute( "UPDATE menu SET category=%s, name=%s, price=%s WHERE id=%s",
    (category, name, price, id)) 

    db.commit()

    print("\n Menu Is updated")


def delete_item():
    id= input("Enter Product Id to delete: ")
    cursor.execute("DELETE FROM menu WHERE id=%s",(id,))
    db.commit()
    print("Your product is deleted successfully")   



def view_menu():
    cursor.execute("SELECT * FROM menu")
    rows= cursor.fetchall()


    if rows:
        headers= ["id","category","name","price"]
        print(tabulate(rows, headers=headers, tablefmt="grid"))
    else:
        print("No Menu Available!")




def check_login():
    user_email = input("Enter Your Email: ")
    user_password = input("Enter Your password: ")
    cursor.execute("SELECT * FROM admin WHERE email=%s and password =%s", (user_email, user_password))
    row = cursor.fetchone()
    # print(row[1])
    if row is not None:
        print("User Login Successfully")
        admin_menu()
        
    else:
        print("Email and Password not match!")

def display_menu():
    print("\n==============CHATORE==============\n")
    view_menu()

# ====Add food items to cart=====

def add_to_cart():

    product_id = int(input("Enter Product ID: "))
    Qty = int(input("Enter Product Qty: "))

    cursor.execute("INSERT INTO cart (product_id, qty) VALUES  (%s, %s)", (product_id,Qty))
    db.commit()

    

    print("Your product added to cart")
## ======to viwe cart ==========

def viwe_cart():
    cursor.execute("""SELECT cart.id, menu.name, menu.category, menu.price, cart.qty, cart.qty * menu.price as total
    FROM `cart` 
    INNER JOIN menu ON cart.product_id = menu.id;""")
    rows= cursor.fetchall()

    print(rows)
    if rows:
            headers= ["id","name","category","price","qty", "total"]
            print(tabulate(rows, headers=headers, tablefmt="grid"))
    else:
            print("No Menu Available!")

def calculate_all():            
    
    cursor.execute("""SELECT SUM( cart.qty * menu.price) as total
        FROM `cart` 
        INNER JOIN menu ON cart.product_id = menu.id;""")

    final = cursor.fetchone()
    print(final[0])

### TO UPDATE CART######
def update_cart():
    print("\nEnter new details if you want to change else blank field\n")
    id = int(input("Enter your product Id to change: "))
    
    cursor.execute("SELECT id, qty FROM cart WHERE id = %s",(id,))
    rows = cursor.fetchone()
    if not rows:
        print("Cart is Empty!!")
        return

    quntity = int(input(f"Enter your new Quntity {[rows[1]]} ")) or rows[1]

    cursor.execute("UPDATE cart SET qty = %s",(quntity,))
     
    db.commit()
    print("\n YOUR CART UPDATED \n")


def delete_cart():
        id = input("Enter product Id to delete from cart: ")
        cursor.execute("DELETE FROM cart WHERE id = %s",(id,))
        db.commit()
        print("Your cart item is deleted!!, THANK YOU")




def user_login():
    while True:
        print("\n=========RESTURANT MANAGEMENT SYSTEM==============\n")
        print("Type Login For Admin ")
        print("1. Display Menu")
        print("2. Add food items to cart")
        print("3. View Cart")
        print("4. Calculate totle bill")
        print("5. Update your cart")
        print("6. Delete cart")
        print("\n==================================================\n")

    
         


        choice = input("Enter Your Choice: ")
        if choice == "login":
            print("\n========WELCOME ADMIN PANEL=========")
        
            check_login()
            print("\n========WELCOME ADMIN PANEL=========")

        elif choice == "1":
            display_menu()  

        elif choice== "2":
            add_to_cart()

        elif choice== "3":
            viwe_cart() 

        elif choice=="4":
            print("THIS IS YOU TOTLE BILL: "),calculate_all()

        elif choice =="5":
            update_cart()

        elif choice == "6":
            delete_cart()

            



        else:
            print("Invalid Choice")




def admin_menu():
    while True:
        print("1. Add Menu")
        print("2. View Menu")
        print("3. Edit Menu")
        print("4. Delete Item")
        print("5. Back To Menu")
        


        choice = input("Enter your choice:  ")

        if choice == "1":
            print("=====ADD MENU=====")
            category= input("VEG 0r NON-VEG :  ")
            name = input("Enter product name : ")
            price = input("Enter product price:  ")
            add_menu(category, name, price)

        elif choice == "2":
             print("===== VIEW MENU =====")

             view_menu() 


        elif choice =="3":
            print("===Edit Menu===")
            edit_menu()

        elif choice=="4":
            print("===Delete Item===")
            delete_item()

        elif choice == "5":
            user_login()

         
                  


        else:
            print("=====WRONG INTPUT=====")       
                    

