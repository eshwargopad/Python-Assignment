# Write a program to count unique number of vowels using sets in a given string.
# Lowercase and upercase vowels will be taken as different.
# Input:Str1 = "hands-on data science mentorship progrAm with live classes at affordable fee only on CampusX"
# Output:No of unique vowels-6

Str1 = "hands-on data science mentorship progrAm with live classes at affordadle fee only on campusX"
vowels = "aeiouAEIOU"
found_vowles = set()


for char in Str1:
    if char in vowels:
        found_vowles.add(char)

print("No of unique vowels-",len(found_vowles))