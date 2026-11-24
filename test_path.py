import os
print("--- PATH CHECK ---")
print("Your terminal is currently running from:")
print(os.getcwd())
print("\nYour script file is physically located at:")
print(os.path.dirname(os.path.abspath(__file__)))
