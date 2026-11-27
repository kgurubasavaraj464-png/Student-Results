
from student import calculate_result

# Total marks test

def test_total_marks():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["total"] == 350


# Percentage test

def test_percentage():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["percentage"] == 70


# Result status tests

def test_pass_result():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["result"] == "PASS"


def test_fail_result():
    s = calculate_result("Rahul", [80, 70, 30, 60, 50])
    assert s["result"] == "FAIL"


# Eligibility tests

def test_eligible_student():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["eligibility"] == "ELIGIBLE"


def test_not_eligible_student():
    s = calculate_result("Priya", [50, 50, 50, 50, 50])
    assert s["eligibility"] == "NOT ELIGIBLE"


def test_exactly_60_percent():
    s = calculate_result("Amit", [60, 60, 60, 60, 60])
    assert s["eligibility"] == "NOT ELIGIBLE"


def test_minimum_passing_marks():
    s = calculate_result("Ravi", [35, 35, 35, 35, 35])
    assert s["result"] == "PASS"
    assert s["eligibility"] == "NOT ELIGIBLE"
