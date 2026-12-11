"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions. --> var = input.strip()
    Success: ("OK", numeric_result, ""). --> returns in the else statement
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code). --> returns in the first 3 if statements

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO. --> if statements
    See the brief for the full contract. You may add small helper functions.
    """

    operation = operation.strip()
    valid_operations = ["add", "subtract", "multiply", "divide"]
# Check if operation nput is valid
    if (operation not in valid_operations):
        return ("ERROR", "", "UNKNOWN_OPERATION")
# Check if number inputs are valid
    try:
        a_num = float(a_text.strip())
        b_num = float(b_text.strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")
# Check if number inputs are empty
    if (a_num == "" or b_num == ""):
        return ("ERROR", "", "INVALID_NUMBER")
# Check if inputs are trying to divide by zero
    elif ((operation == "divide") and (b_num == 0)):
        return ("ERROR", "", "DIVISION_BY_ZERO")
# Inputs are all vaild so call correct function and return the tupple
    else:
        if(operation == "add"):
            numeric_result =  add(a_num, b_num)
            return ("OK", numeric_result, "")
        elif(operation == "subtract"):
            numeric_result = subtract(a_num, b_num)
            return ("OK", numeric_result, "")
        elif(operation == "multiply"):
            numeric_result = multiply(a_num, b_num)
            return ("OK", numeric_result, "")
        else:
            numeric_result = divide(a_num, b_num)
            return ("OK", numeric_result, "")


