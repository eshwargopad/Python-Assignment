 # Write a program to add item 7000 after 6000 in the following Python List

#	list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
#	Output:

#	[10, 20, [300, 400, [5000, 6000, 7000], 500], 30, 40]

list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]

# Accessing the inner list:
# list1[2] is the 3rd item: [300, 400, [5000, 6000], 500]
# list1[2][2] is the 3rd item of THAT list: [5000, 6000]
list1[2][2].append(7000)

print(list1)
