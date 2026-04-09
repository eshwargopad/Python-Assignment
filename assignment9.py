# Shortlist Students for a Job role Ask user to input students record and store in tuples for each record.
# Then Ask user to input three things he wants in the candidate-Primary Skill, Higher Education, Year of Graduation.
# Show every students record in form of tuples if matches all required criteria.
# It is assumed that there will be only one primry skill.
# If no such candidate found, print No such candidate
# Input:
        #Enter No of records- 2
        #Enter Details of student-1
        #Enter Student name- Manohar
        #Enter Higher Education- B.Tech
        #Enter Primary Skill- Python
        #Enter Year of Graduation- 2022
        #Enter Details of student-2
        #Enter Student name- Ponian
        #Enter Higher Education- B.Sc.
        #Enter Primary Skill- C++
        #Enter Year of Graduation- 2020

	#Enter Job Role Requirement
	#Enter Skill- Python
	#Enter Higher Education- B.Tech
	#Enter Year of Graduation- 2022
	#Output:('Manohar', 'B.tech', 'Python', '2022')


# 1. Ask for the number of students to record
num_records = int(input("Enter No of records- "))

all_students = []

# 2.Loop to collect data for each student
for i in range(num_records):
    print(f"Enter Details of sutdent-{i+1}")
    name = input("Enter student name- ")
    edu = input("Enter Higher Education- ")
    skill = input("Enter primary skill- ")
    year = input("Enter year of Graduation- ")

    # Store the details in a tuple and add to our list
    student_tuple = (name, edu, skill, year)
    all_students.append(student_tuple)

# 3 ask for the job requirements
print("\nEnter job role requirement")
req_skill = input("Enter skill- ")
req_edu = input("Enter Higher Education- ")
req_year = input("Enter Year of Graduation- ")

# 4 Filer and show matching student
found = False
for student in all_students:
    # Check if the skill (index 2),Education (index 1),and year (index 3) match
    if student[2] == req_skill and student[1] == req_edu and student[3] == req_year:
        print(student)
        found = True

# if no matches were found
if not found:
    print("No such candidate")

