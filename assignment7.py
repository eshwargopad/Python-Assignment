#7. Sort a list of alphanumeric strings based on product value of numeric character in it.
# If in any string there is no numeric character take it's product value as 1.
#Input:['1ac21', '23fg', '456', '098d','1','kls']
#Output:['456', '23fg', '1ac21', '1', 'kls', '098d']

def get_digit_product(s):
    product = 1
    has_digit = False

    for char in s:
        if char.isdigit():
            product = product * int(char)
            has_digit = True


    #if no numbers were found, the problem says use 1
    return product if has_digit else 1

my_list = ['1ac21','23fg','456','098d','1','kls']
my_list.sort(key=get_digit_product,reverse=True)

print(my_list)
