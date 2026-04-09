# Write a python function that receives a list of integers and prints out a histogram of bin size 10
# Input:[13,42,15,37,22,39,41,50]
# Output:{11-20:2,21-30:1,31-40:2,41-50:3}

lst = [13,42,15,37,22,39,41,50]

hist = {}

for num in lst:
    key = (num//10)*10+1
    key_range = f"{key}-{key+9}"
    hist[key_range] = hist.get(key_range,0)+1

print(hist)