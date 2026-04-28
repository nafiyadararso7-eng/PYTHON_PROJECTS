# mini supermarket management system
# empty lists that will be appended
names = []
prices = []
quantites = []

menu = [
    "add product",
    "show product",
    "exit",
    "sell product",
    "total inventory",
    "expensive product",
]


def add_product():
    while True:
        p_name = input("product name?: ")
        if p_name == "":
            print("product name is empty")
        else:
            break
    # >price
    while True:
        p_price = input("product price?: ")
        if p_price == "":
            print("empty enter the correct price")
        else:
            price = float(p_price)
            break
    while True:
        p_quantity = input("product quantity?: ")
        if p_quantity == "":
            print("quantity is not valid")
        elif not p_quantity.isdigit():  # is digit try to check if it is only numbers
            print("quantity is not valid")
        else:
            quant = int(p_quantity)
            if quant < 0:
                print("quantity is not valid")
            else:
                break
    names.append(p_name)
    prices.append(price)
    quantites.append(quant)


def show_product():
    if len(names) == 0:
        print("no product available.")
    else:
        print("----------store products-------------")
        for k in range(len(names)):
            print(f"product:{names[k]}--${prices[k]}--quantity:{quantites[k]}")
        print("-----All products in the store-------")


def sell_product():
    # PROBLEM TO SOLVE -SO IF THE PRODUCT DOESNT EXIST IT WILL GET OUT COMPLITLY SO
    # WHAT WE DO IS THAT IF THE PRODUCT DOESNT EXIST WE LOOP IT BACK ASK THE USER WHHAT TO SELL
    # IF THE USER ANSWER THE QUESTION WITH THE CORRECT INVENTORY WE WILL BREAK
    while True:  # check
        product = input("enter any thing for sell (f for finished): ")
        if product == "f":
            break
        elif product in names:
            index = names.index(product)  # >>>>>>>>>this is indexing
            sell_quant = int(input(f"how many {product} do you want to sell ?: "))
            if sell_quant > quantites[index]:
                print("this much quantity doesn't exist in the inventory😔!!!")
            else:
                quantites[index] -= sell_quant
                print("sales has been completed.")  # confirmation message of product
        else:
            print("product doesn't exist")


def total_inventory():
    print("inventory 🏠")
    if names == " ":
        print("The store is empty")
    else:
        total = 0
        for i in range(len(names)):
            multiply = prices[i] * quantites[i]
            total += multiply
        print(f"total inventory:{total}")


def expensive_product():
    if names == " ":
        print("The store is empty")
    else:
        max_price = prices[0]
        max_index = 0
        for i in range(len(prices)):
            if max_price < prices[i]:
                max_price = prices[i]
                max_index = i
        print("most expensive product:", names[max_index])
        print("price:", max_price)


while True:
    print(menu)
    # >user input
    user = input("choose option👆👆?: ").lower()
    if user == "add product":
        add_product()
        # check

    # this part is to show the products that are available in the list
    elif user == "show product":
        show_product()
        # check
    # this part is used to reduce quantity
    # phase 4:
    elif user == "sell product":
        sell_product()
        # check
    elif user == "total inventory":
        total_inventory()
        # check

    elif user == "expensive product":
        expensive_product()
        # check

    elif user == "exit":
        for k in range(len(names)):
            print("product:", names[k])
            print("price:", prices[k])
            print("quantity:", quantites[k])
            print("-----All products in the store-------")
            break

    else:
        print("invalid input")
