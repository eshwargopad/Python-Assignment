#Suppose you are given a list of candy and another list of same size representing no of items of respective candy.

	# i.e -

	#candy_list = ['Jelly Belly','Kit Kat','Double Bubble','Milky Way','Three Musketeers']
	#no_of_items = [10,20,34,74,32]
	#Write a program to show no. of items of each candy type.

	#Output:

	#Jelly Belly-10
	#Kit Kat-20
	#Double Bubble-34
	#Milky Way-74
	#Three Musketeers-32

candy_list = ['Jelly Belly','Kit Kat','Double Bubble','Milky Way','Three Musketeers']
no_of_items = [10,20,34,74,32]

# Display menu
print("---- Candy Menu ----")
print("1. Jelly Belly")
print("2. Kit Kat")
print("3. Double Bubble")
print("4. Milky Way")
print("5. Three Musketeers")

# Take input
choice = int(input("Enter your choice (1-5): "))

# Using if-else
if choice == 1:
    print("Jelly Belly -", no_of_items[0])

elif choice == 2:
    print("Kit Kat -", no_of_items[1])

elif choice == 3:
    print("Double Bubble -", no_of_items[2])

elif choice == 4:
    print("Milky Way -", no_of_items[3])

elif choice == 5:
    print("Three Musketeers -", no_of_items[4])

else:
    print("Invalid choice")

# ALL candy will print at a time
#for i in range(len(candy_list)):
#    print(f"{candy_list[i]}={no_of_items[i]}")

