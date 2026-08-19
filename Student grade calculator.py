print("==============================")
print("     STUDENT GRADE CALCULATOR")
print("==============================")

Name = input("Enter Your Name: ")
Maths_Mark = int(input("Enter Your Maths Mark: "))
Physics_Mark = int(input("Enter Your Physics Mark: "))
Chemistry_Mark = int(input("Enter Your Chemistry Mark: "))
Cs_Mark = int(input("Enter Your CS Mark: "))

TOTAL = Maths_Mark + Physics_Mark + Chemistry_Mark + Cs_Mark
AVERAGE = TOTAL / 4

if AVERAGE >= 90:
    GRADE = "A"
elif AVERAGE >= 80:
    GRADE = "B"
elif AVERAGE >= 50:
    GRADE = "C"
elif AVERAGE >= 40:
    GRADE = "D"
else:
    GRADE = "E"

if GRADE == "A" or GRADE == "B" or GRADE == "C" or GRADE == "D":
    RESULT = "PASS"
else:
    RESULT = "FAIL"

print("==============================")
print("          RESULT")
print("==============================")
print("Name:", Name)
print("Total:", TOTAL)
print("Average:", AVERAGE)
print("Grade:", GRADE)
print("Result:", RESULT)
print("==============================")
