myList = ["Earth", "Fire", "Wind", "Water"]
print("Before Changing:", myList)

choice = input("Type 'all' to change all elements or 'one' to change a single element: ")

if choice == "all":
    for i in range(len(myList)):
        myList[i] = input(f"Enter new element for position {i+1}: ")
elif choice == "one":
    pos = int(input("Enter the position to change (1-4): "))
    new_elem = input("Enter the new element: ")
    myList[pos - 1] = new_elem

print("After Changing:", myList)