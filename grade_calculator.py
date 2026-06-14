# Student Grade Calculator

marks = []

for i in range(5):
    mark = float(input(f"Enter marks for Subject {i+1}: "))
    marks.append(mark)

total = sum(marks)
percentage = total / 5

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

print("\n----- Result -----")
print("Total Marks:", total)
print("Percentage:", percentage)
print("Grade:", grade)