print("Enter Marks Obtained in 5 Subjects: ")
mark1 = int(input("Subject 1: "))
mark2 = int(input("Subject 2: "))
mark3 = int(input("Subject 3: "))
mark4 = int(input("Subject 4: "))
mark5 = int(input("Subject 5: "))

total = mark1 + mark2 + mark3 + mark4 + mark5
avg = total / 5

print("\n--- Mark Sheet ---")
print("Total Marks:", total)
print("Percentage:", avg)

if avg >= 90:
    print("Grade: A+")
elif avg >= 80:
    print("Grade: A")
elif avg >= 70:
    print("Grade: B")
elif avg >= 60:
    print("Grade: C")
elif avg >= 50:
    print("Grade: D")
else:
    print("Grade: F")
