
maths = float(input("Enter Mathematics mark: "))
python = float(input("Enter Python mark: "))
chemistry = float(input("Enter Chemistry mark: "))

total = maths + python + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
