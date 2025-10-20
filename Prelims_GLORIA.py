print('welcome to ticketing system')
print('-----------------------')

def get_name():
    return input("Enter your name: ")

def get_age():
    return int(input("Enter your age: "))

def get_civilStatus():
    return input("Enter your civil status (single/married/complicated): ")

def get_tickets():
    print('tickets available: [1] economy - 5000 [2] business - 10000 [3] first class - 15000')
    choice = int(input("kindly choose your ticket class (1-3): "))
    if choice == 1:
        return "economy", 5000
        print('you chose economy')
    elif choice == 2:
        return "business", 10000
        print('you chose business')
    elif choice == 3:
        return "first class", 15000
        print('you chose first class')
    else:
        print("wag na sumuko ka na, mag-economy ka na lang")
        return "economy", 5000

def luggage_weight():
    return float(input("enter luggage weight (kg): "))

def luggage_fee(weight):
    if weight <= 10:
        return 0
    else:
        return (weight - 20) * 100

def displayInformation(name, age, civil_status, ticket, ticket_price, luggage, fee, total):
    print('-----Information---------')
    print('name:', name)
    print('age:', age)
    print('civil status:', civil_status)
    print('ticket class:', ticket)
    print('ticket price:', ticket_price)
    print('luggage weight:', luggage, "kg")
    print('luggage fee:', fee)
    print('total payment:', total)

name = get_name()
age = get_age()
civil_status = get_civilStatus()
ticket, ticket_price = get_tickets()
luggage = luggage_weight()
fee = luggage_fee(luggage)
total = ticket_price + fee

displayInformation(name, age, civil_status, ticket, ticket_price, luggage, fee, total)
