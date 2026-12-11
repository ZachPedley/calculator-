from batch_calculator import process_calculation
#Import calculator for regression tests
from calculator import add, subtract, multiply, divide
#Import pytest for decimal results
from pytest import approx


#original test
def test_add():
    assert process_calculation("add", "4", "6") == ("OK", 10, "")
#Basic/Normal tests
def test_subtract():
    assert process_calculation("subtract", "10", "5") == ("OK", 5, "")
def test_multiply():
    assert process_calculation("multiply", "5", "2") == ("OK", 10, "")
def test_divide():
    assert process_calculation("divide", "6", "3") == ("OK", 2, "")

#Regression tests
def test_add_still_works():
    assert add(2, 2) == 4
def test_subtract_still_works():
    assert subtract(4, 3) == 1
def test_multiply_still_works():
    assert multiply(3, 5) == 15
def test_divide_still_works():
    assert divide(6, 3) == 2

#Testing boundries
def test_add_whitespace():
    assert process_calculation(" add ", " 2", "3  ") == ("OK", 5, "")
def test_subtract_decimal():
    assert process_calculation("subtract", "5", "2.5") == ("OK", approx(2.5), "")
def test_add_negative():
    assert process_calculation("add", "10", "-5") == ("OK", 5, "")
def test_multiply_by_zero():
    assert process_calculation("multiply", "5", "0") == ("OK", 0, "")

#Test error codes
def test_invalid_operation():
    assert process_calculation("power", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
def test_one_invalid_number():
    assert process_calculation("multiply", "abc", "5") == ("ERROR", "", "INVALID_NUMBER")
def test_two_invalid_numbers():
    assert process_calculation("multiply", "abc", "def") == ("ERROR", "", "INVALID_NUMBER")
def test_division_by_zero():
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
def test_all_incorrect_inputs():
    assert process_calculation("power", "abc", "def") == ("ERROR", "", "UNKNOWN_OPERATION")
