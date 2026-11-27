
from student import calculate_result

def test_total_marks():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["total"] == 350

def test_percentage():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["percentage"] == 70

def test_pass_result():
    s = calculate_result("Rahul", [80, 70, 90, 60, 50])
    assert s["result"] == "PASS"

def test_fail_result():
    s = calculate_result("Rahul", [80, 70, 30, 60, 50])
    assert s["result"] == "FAIL"

def test_minimum_passing_marks():
    s = calculate_result("Rahul", [35, 35, 35, 35, 35])
    assert s["result"] == "PASS"
