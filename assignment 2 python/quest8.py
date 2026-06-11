#menu driven product management system
products = {}

while True:
    print("\n1.Add Product")
    print("2.View Products")
    print("3.Delete Product")
    print("4.Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Product Name: ")
        price = float(input("Price: "))
        products[name] = price

    elif choice == 2:
        print(products)

    elif choice == 3:
        name = input("Enter product name: ")
        if name in products:
            del products[name]

    elif choice == 4:
        break

    else:
        print("Invalid Choice")