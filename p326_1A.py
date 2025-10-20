myList = ["Earth", "Fire", "Wind", "Water"]
print("Before Changing:", myList)

change = (input("Enter 1 to change all, or 2 to change one: "))

if "1" in change:
    new1 = input("Enter new element: ")
    new2 = input("Enter new element: ") 
    new3 = input("Enter new element: ")
    new4 = input("Enter new element: ")
    myList[0] = new1
    myList[1] = new2
    myList[2] = new3
    myList[3] = new4
    print("After Changing:", myList)
    
elif "2" in change:
    print(myList)
    pos = int(input("Enter position to change (1-4): "))
    new = input("Enter new element: ")
    myList[pos - 1] = new
    print("After Changing:", myList)

else:
    print("Invalid input") 
   
    

