
import sys

def calculate_result(name, marks):

    total = sum(marks)
    percentage = total / 5

    if all(mark >= 35 for mark in marks):
        result = "PASS"
    else:
        result = "FAIL"

    if percentage > 60:
        eligibility = "ELIGIBLE"
    else:
        eligibility = "NOT ELIGIBLE"

    return {
        "name": name,
        "total": total,
        "percentage": percentage,
        "result": result,
        "eligibility": eligibility
    }


if __name__ == "__main__":

    if len(sys.argv) != 7:
        print("Usage: python student.py name mark1 mark2 mark3 mark4 mark5")
        sys.exit(1)

    name = sys.argv[1]
    marks = list(map(int, sys.argv[2:7]))

    student = calculate_result(name, marks)

    print("Student Result")
    print("Name:", student["name"])
    print("Total Marks:", student["total"])
    print("Percentage:", student["percentage"], "%")
    print("Result:", student["result"])
    print("Eligibility:", student["eligibility"])
