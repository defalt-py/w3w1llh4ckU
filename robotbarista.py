# I WAZ HERE KYLE LABARGE HAHAHAHAHAHHA
#Greeting the customer.
print("Hello, welcome to NetworkChuck Coffee!")

#Asking the customer his/her name with the input() function and store that in the variable *name*.
name = input("What is your name?\n")

#Greet the customer with their name, using concatenation.
if name == "Ben" or name == "Debra" or name == "Loki":
    evil_status = input("Are you EVIL... by chance?\n")
    #MAKE A OPTION FOR NO
    good_deads = int(input("How many good deeds have you done today?\n"))
    if evil_status == "Yes" and good_deads < 3:
        print("You aren't allowed in " + name + "... GO AWAY!")
        exit()
    else:
        print("Oh, so you're one of the nice friendly " + name + "s, Come on in!\n")
else:
    print("Hello " + name + ", Thank you for coming in today!\n")

#Menu
menu = "Coffee, Latte, Espresso, Cappucino, Frappuccino\n"

#Ask the customer what they would like to order from the menu and store it in the variable *order*.
order = input(name + ", What would you like to order? Here is what is what we are serving.\n" + menu)

#Defines the price of all items
if order == "Coffee":
    price = 2.99
elif order == "Latte":
    whip = input("Would you like whip cream on top?\n")
    if whip == "Yes":
        price = 11.99
    else:
        price = 8.99
elif order == "Espresso":
    price = 9.99
elif order == "Cappucino":
    price = 10.99
elif order == "Frappuccino":
    price = 13.99
else:
    print("Sorry, we don't have that here.")
    exit()
    price = 0
#Ask the customer how much *drink* they would like?
quantity = int(input("How many " + order + "s would you like?\n"))

total = price * int(quantity)

#print("Okay! " + quantity + order + "s coming right up!")

print("Your total is: $" + str(total))

print("Sounds good " + name + ", we'll have your " + str(quantity) + " " + order + " ready for you in a moment!")


