import csv
import pandas as pd
import matplotlib.pyplot as plt

FILENAME = "students.csv"

# Create CSV with headers if it doesn't exist
try:
    with open(FILENAME, "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll No", "Name", "Maths", "Science", "English", "Total", "Percentage", "Grade"])
except FileExistsError:
    pass

# Calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "Fail"

# Add Student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = []

    subjects = ["Maths", "Science", "English"]
    for subject in subjects:
        mark = float(input(f"Enter marks for {subject} (out of 100): "))
        marks.append(mark)

    total = sum(marks)
    percentage = round(total / len(marks), 2)
    grade = calculate_grade(percentage)

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, *marks, total, percentage, grade])

    print("\n✅ Student record added successfully!\n")

# Display Students
def display_students():
    df = pd.read_csv(FILENAME)
    if df.empty:
        print("❌ No records found.\n")
    else:
        print("\n--- Student Records ---")
        print(df.to_string(index=False))

# Search Student
def search_student():
    roll = input("Enter Roll Number to Search: ")
    df = pd.read_csv(FILENAME)
    result = df[df["Roll No"].astype(str) == roll]
    if result.empty:
        print("❌ Student not found.")
    else:
        print(result.to_string(index=False))

# Update Student
def update_student():
    roll = input("Enter Roll Number to Update: ")
    df = pd.read_csv(FILENAME)

    if roll not in df["Roll No"].astype(str).values:
        print("❌ Student not found.")
        return

    for index, row in df.iterrows():
        if str(row["Roll No"]) == roll:
            new_name = input(f"Name ({row['Name']}): ") or row['Name']
            new_maths = input(f"Maths ({row['Maths']}): ") or row['Maths']
            new_science = input(f"Science ({row['Science']}): ") or row['Science']
            new_english = input(f"English ({row['English']}): ") or row['English']

            total = float(new_maths) + float(new_science) + float(new_english)
            percentage = round(total/3, 2)
            grade = calculate_grade(percentage)

            df.loc[index] = [roll, new_name, float(new_maths), float(new_science), float(new_english), total, percentage, grade]
            df.to_csv(FILENAME, index=False)
            print("\n✅ Student record updated successfully!\n")
            break

# Delete Student
def delete_student():
    roll = input("Enter Roll Number to Delete: ")
    df = pd.read_csv(FILENAME)

    if roll not in df["Roll No"].astype(str).values:
        print("❌ Student not found.")
        return

    df = df[df["Roll No"].astype(str) != roll]
    df.to_csv(FILENAME, index=False)
    print("\n✅ Student record deleted successfully!\n")

# Visualize Marks
def visualize_marks():
    df = pd.read_csv(FILENAME)
    if df.empty:
        print("❌ No data to visualize.")
        return

    subjects = ["Maths", "Science", "English"]
    avg_marks = [df[sub].mean() for sub in subjects]

    plt.bar(subjects, avg_marks)
    plt.title("Average Marks per Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.show()

# Main Menu Loop
while True:
    print("\n=== Student Result Management System ===")
    print("1. Add Student Record")
    print("2. Display All Records")
    print("3. Search Student")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Visualize Marks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        visualize_marks()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Please try again.")
