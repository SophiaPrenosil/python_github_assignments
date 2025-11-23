# Lego Building Time Tracker
# Asks user for the daily time spent building legos and estimates the weekly hours. This time tracker includes inputing data, calculations, and a clear outputing format for the user.

# How to Run
# Open a terminal in the project folder and run it.

print("Welcome to my Python program!")
# Add project folder and initial app.py with my welcome message

hours = input("How many hours did you spend building legos?")
# Add user input to the prompt

hours = float(hours)
weekly_hours = hours * 7
# Added a calculation based off of the user's input

print(f"You are on track to build legos {weekly_hours} hours this week.")
# Added a formatted output, displaying the calculation results

try:
    hours = float(hours)
except ValueError:
    print("Please enter a vaild number.")
    exit()
# Added a basic error handling for the user input

# Final Cleaned up the Code, added comments, and finalize the program.
