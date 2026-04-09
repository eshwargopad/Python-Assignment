#Find list of common unique items from two list. and show in increasing order
#Input:num1 = [23,45,67,78,89,34]
#	num2 = [34,89,55,56,39,67]
#	Output:[34, 67, 89]

list1 = [23,45,67,78,89,34]
list2 = [34,89,55,56,39,67]

common = []
for i in list1:
    if i in list2:
        common.append(i)

common.sort()
print(common)