subject = input("Enter subject name: ")
prelim = float(input("Enter Prelim grade: "))
midterm = float(input("Enter Midterm grade: "))
finals = float(input("Enter Final grade: "))


final_grade = (prelim * 0.30) + (midterm * 0.30) + (finals * 0.40)

if 94 <= final_grade <= 100:
    remarks = "Excellent"
elif 88 <= final_grade <= 93:
    remarks = "Above Average"
elif 82 <= final_grade <= 87:
    remarks = "Average"
elif 75 <= final_grade <= 81:
    remarks = "Below Average"
else:
    remarks = "Failed"

print("\nSubject:", subject)
print("Final Grade:", round(final_grade, 2))
print("Remarks:", remarks)