try:
    marks = float(input("Enter student marks: "))

    # Validation
    if marks < 0 or marks > 100:
        print("Invalid input! Marks should be between 0 and 100.")

    else:
        # Grade Assignment
        if marks >= 90:
            grade = "A"
        elif marks >= 75:
            grade = "B"
        elif marks >= 50:
            grade = "C"
        else:
            grade = "Fail"

        print("Grade:", grade)

        # Pass/Fail Check
        if marks >= 50:
            print("Status: Passed")
        else:
            print("Status: Failed")

except ValueError:
    print("Invalid input! Please enter numeric values only.")