#Running Sum on list Write a program to print a list after performing running sum on it.
#	Input: list1 = [1,2,3,4,5,6]
#	Output: [1,3,6,10,15,21]

list1 = [1,2,3,4,5,6]
output = []
running_total = 0

for i in list1:
    running_total = running_total + i
    output.append(running_total)

print(output)
