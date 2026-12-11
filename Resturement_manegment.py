#Resturement Coustmer menegment system
#here i used dictonery data type
#membership operator
# if/ else function
menu = {'Pizza':50,'Pasta':40,
        'Burger':55,'Coffee':60,
        'Lassi':80,'Kurkure':10

        }

#Great
print('Welcome to our cafe')
print('Pizza: 50\nPasta: 40\nBurger: 55\nCoffee: 60\nLassi: 80\nKurkure: 10')

order_total = 0
#80 +50 = 130

item_1 = input("Enter the name of item you want to order = ")

if item_1 in menu:   #member ship operators
    order_total += menu[item_1]
    print(f'Your item {item_1} has been added to your ordr')

else:
    print(f'Ordered item {item_1} is not available yet ')

#add another item

another_order =input('DO you waant to add another item ? (Yes/No) ')
if another_order == "Yes":
    item_2 = input('Enter the name of second item = ')
    if item_2 in menu:
        order_total += menu[item_2]
        print(f'Item {item_2} has been added to order')
    else:
        print(f'Ordered item{item_2} not available /')

#add more another item

another_order1 =input('Do you want to add more item ? (yes/no)')
if another_order1 == 'yes':
    item_3 = input('Enter the name of third item = ')
    if item_3 in menu:
        order_total += menu[item_3]
        print(f'Ordered item{item_3} is added to order')
    else:
        print(f'Ordered item{item_3} is not avialable')

print(f'The total amount of items to pay  is {order_total}')

