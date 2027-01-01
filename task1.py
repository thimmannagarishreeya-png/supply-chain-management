vendor=[ ]

def add_vendor():
    print("Enter vendor details:")
    vendor_id=int(input("Enter vendor ID: "))
    vendor_name=input("Enter vendor name: ")
    vendor_location=input("Enter vendor location: ")
    vendor_cont_no=int(input("Enter vendor contact number: "))
    vendor_rating=float(input("Enter vendor rating: "))
    vendor.append((vendor_id, vendor_name, vendor_location, vendor_cont_no, vendor_rating))
    print("Vendor added successfully!")

def display__reg_vendors():
    if not vendor:
        print("no vendor available")
    else:
        print("vendor available")
    for v in vendor:
        print("id:",v[0],"name:",v[1],"location:",v[2],"contact number:",v[3],"rating:",v[4])

def search_vendor():
    vendor_id=int(input("Enter vendor ID to search: "))
    found=False
    for v in vendor:
        if v[0]==vendor_id:
            print("vendor found")
            print("id:",v[0],"name:",v[1],"location:",v[2],"contact number:",v[3],"rating:",v[4])
            found=True
            break 
    if found==False:
        print("vendor not found")

product=[ ]

def add_product():
    print("Enter product details:")
    product_id=int(input("Enter product ID: "))
    product_name=input("Enter product name: ")
    product_category=input("Enter product category: ")
    product_price=int(input("Enter product price: "))
    available_stock=int(input("Enter available stock: "))
    product.append([product_id, product_name, product_category, product_price, available_stock])
    print("Product added successfully!")

def display_available_products():
    if not product:
        print("no product available")
    else:
        print("product available")
    for p in product:
        print("id:",p[0],"name:",p[1],"category:",p[2],"price:",p[3],"available stock:",p[4])

def  low_cost_product():
        for p in product:
            if p[3] < 500:  
                print("id:",p[0],"name:",p[1],"category:",p[2],"price:",p[3],"available stock:",p[4])

def display_product_category():
    category=input("Enter product category to display: ")
    for p in product:
        if p[2]==category:
            print("id:",p[0],"name:",p[1],"category:",p[2],"price:",p[3],"available stock:",p[4])

order=[ ]

def create_order():
    print("Enter order details:")
    product_id=int(input("Enter product ID: "))
    quantity=int(input("Enter quantity: "))
    order.append((product_id, quantity))
    print("Order created successfully!")

    for p in product:
        if p[0]==product_id:
            if p[4]>=quantity:
                amount=p[3]*quantity
                p[4]=p[4]-quantity
                print(("Order amount:",amount,"product_id:",p[0],"product_name:",p[1],"quantity:",p[4]))
            else:
                print("Insufficient stock for product ID:",product_id)

def vendor_performance():
    vendor_id=int(input("Enter vendor ID to check performance: "))
    found=False
    for v in vendor:
        if v[0]==vendor_id:
            if v[4]>=4.5:
                print("excellent performance") 
            elif v[4]>=3.5:
                print("good performance")
            elif v[4]>=2.5:
                print("average performance")
            else:
                print("poor performance")
            found=True
            break
    if found == False:
        print("vendor not found")

def menu():
    while True:
        print(" 1 add vendor")
        print(" 2 display registered vendors")
        print(" 3 search vendor")
        print(" 4 add product")
        print(" 5 display all products")
        print(" 6 low cost products")
        print(" 7 create order")
        print(" 8 vendor performance")
        print(" 9 exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_vendor()
        elif choice == "2":
            display__reg_vendors()
        elif choice == "3":
            search_vendor()
        elif choice == "4":
            add_product()
        elif choice == "5":
            display_available_products()
        elif choice == "6":
            low_cost_product()
        elif choice == "7":
            create_order()
        elif choice == "8":
            vendor_performance()
        elif choice == "9":
            print("Exiting...")
            break
        else:
            print("invalid")
menu()



