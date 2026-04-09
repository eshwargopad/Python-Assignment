# Convert a list of Tuples into Dictionary.
# Example 1:
# Input:[("akash", 10), ("gaurav", 12), ("anand", 14), ("suraj", 20), ("akhil", 25), ("ashish", 30)]
# Output:{'akash': [10], 'gaurav': [12], 'anand': [14], 'suraj': [20], 'akhil': [25], 'ashish': [30]}
# Example 2:
# Input:[('A', 1), ('B', 2), ('C', 3)]
# Output:{'A': [1], 'B': [2], 'C': [3]}

input_data = [("akash", 10),("gaurav",12),("anand",14)]
result_dict ={}

for name, value in input_data:
    result_dict[name] = [value]

print(result_dict)

