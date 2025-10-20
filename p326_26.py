#for(int i = 0; i < 10; i++){
# System.out.println(i);
#}
#0
#1
#2
#3
#4
#5

for i in range(6):
    print(i)
print("-----")
#for(int i = 2; i < 5; i++){
# System.out.println(i);
#}
#2
#3
#4
#5

for i in range(2, 6):
    print(i)

print("-----")

for i in range(10,2, -2):
    print(i)

#*
#**
#***
#****   
#*****
for i in range(1, 6):

    for j in range(1, i+1):
        print("*", end="")
    print()

for x in 'banana':
    print(x)

print("-----")

ask = int(input("Enter a number: "))
ask2 = int(input("Enter number for multiplier: "))
for num1 in range(1, ask2 + 1):
    print(ask, "x", num1, "=", ask * num1)
    print()
