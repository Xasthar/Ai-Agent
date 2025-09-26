from functions.run_python import *

print("Result for current file:")
print(run_python_file("calculator", "main.py"))

print("Result for current file:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("Result for current file:")
print(run_python_file("calculator", "tests.py"))

print("Result for current file:")
print(run_python_file("calculator", "../main.py"))

print("Result for current file:")
print(run_python_file("calculator", "nonexistent.py"))