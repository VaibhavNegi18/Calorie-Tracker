# Project: Daily Calorie Tracker CLI
# Name: Vaibhav Negi
# Roll No: 2501010012
# Date: 06 Oct 2025
# Assignment-
# Command-line Python program to record meal names and
# calorie intake, calculate total and average calories, and
# check if they fit within a daily calorie goal.
import datetime

#Task 1: Welcome Message
print("  Welcome to the Daily Calorie Tracker  ")
print("Track your meals, calories, and see if you’re within")
print("your healthy daily calorie goal.")

#Task 2: Input & Data Collection
meal_names = []
meal_calories = []

count = int(input("How many meals would you like to record today? "))

for i in range(count):
    print(f"Meal {i+1}:")
    name = input("Enter meal name: ")
    cal_value = float(input("Enter calorie count: "))
    meal_names.append(name)
    meal_calories.append(cal_value)

#Task 3: Calorie Calculations
total = sum(meal_calories)
average = total / len(meal_calories)

limit = float(input("\nEnter your daily calorie limit: "))

#Task 4: Limit Check
if total > limit:
    status = "️ You have gone OVER your daily limit!"
else:
    status = " You stayed WITHIN your daily limit!"

#Task 5: Formatted Output
print(" DAILY REPORT ")
print(f"{'Meal Name':<18}{'Calories'}")
for i in range(len(meal_names)):
    print(f"{meal_names[i]:<18}{meal_calories[i]}")
    
print(f"{'Total Calories:':<18}{total:.2f}")
print(f"{'Average per meal:':<18}{average:.2f}")
print(status)


#task 6:Saving your file
choice = input("Do you want to save your report? (yes/no): ").strip().lower()

if choice == "yes":
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    with open("calorie_log.txt", "w") as file:
        file.write("=== Calorie Tracker Report ===\n")
        file.write(f"Date: {now}\n\n")
        for i in range(len(meal_names)):
            file.write(f"{meal_names[i]:<18}{meal_calories[i]} cal\n")
        file.write("-" * 40 + "\n")
        file.write(f"Total: {total:.2f} cal\n")
        file.write(f"Average: {average:.2f} cal\n")
        file.write(f"Status: {status}\n")

    print("Report saved successfully as 'calorie_log.txt'!")
else:
    print("No file saved. Keep tracking your meals daily! ")

