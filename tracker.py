import csv
import os
import matplotlib.pyplot as plt

FILE_NAME = "students.csv"


def calculate_grade(marks):
    if marks >= 90:
        return "O"
    elif marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks >= 35:
        return "D"
    else:
        return "Fail"


def add_student():
    name = input("\nEnter student name: ").strip()

    try:
        marks = float(input("Enter marks out of 100: "))
        if not (0 <= marks <= 100):
            print("Marks must be between 0 and 100.")
            return

        attendance = float(input("Enter attendance percentage: "))
        if not (0 <= attendance <= 100):
            print("Attendance must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input! Please enter numbers for marks and attendance.")
        return

    grade = calculate_grade(marks)
    status = "At Risk" if attendance < 75 else "Safe"

    print("\n--- Student Summary ---")
    print(f"Name: {name}")
    print(f"Marks: {marks} | Attendance: {attendance}%")
    print(f"Grade: {grade} | Status: {status}")

    file_exists = os.path.isfile(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Marks", "Attendance", "Grade", "Status"])
        writer.writerow([name, marks, attendance, grade, status])

    print("Saved to students.csv!")


def view_students():
    if not os.path.isfile(FILE_NAME):
        print("\nNo student records found yet.")
        return

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("\nNo student records found yet.")
        return

    print("\n--- All Saved Students ---")
    print(f"{'Name':<20} {'Marks':<8} {'Attendance':<12} {'Grade':<7} {'Status'}")
    print("-" * 60)
    for row in rows[1:]:
        print(f"{row[0]:<20} {row[1]:<8} {row[2]:<12} {row[3]:<7} {row[4]}")


def show_summary():
    if not os.path.isfile(FILE_NAME):
        print("\nNo student records found yet.")
        return

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    if not records:
        print("\nNo student records found yet.")
        return

    total = len(records)
    avg_marks = sum(float(r["Marks"]) for r in records) / total
    at_risk = sum(1 for r in records if r["Status"] == "At Risk")

    print("\n--- Class Summary ---")
    print(f"Total Students: {total}")
    print(f"Average Marks:  {avg_marks:.2f}")
    print(f"At Risk Count:  {at_risk}")


def search_student():
    if not os.path.isfile(FILE_NAME):
        print("\nNo student records found yet.")
        return

    query = input("\nEnter student name to search: ").strip().lower()
    found = False

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if query in row["Name"].lower():
                if not found:
                    print("\n--- Search Results ---")
                    print(f"{'Name':<20} {'Marks':<8} {'Attendance':<12} {'Grade':<7} {'Status'}")
                    print("-" * 60)
                print(f"{row['Name']:<20} {row['Marks']:<8} {row['Attendance']:<12} {row['Grade']:<7} {row['Status']}")
                found = True

    if not found:
        print(f"No student found matching '{query}'.")


def show_chart():
    if not os.path.isfile(FILE_NAME):
        print("\nNo student records found yet.")
        return

    names = []
    marks = []
    colors = []

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            names.append(row["Name"])
            marks.append(float(row["Marks"]))
            colors.append("tomato" if row["Status"] == "At Risk" else "mediumseagreen")

    if not names:
        print("\nNo student records found yet.")
        return

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, marks, color=colors)
    plt.ylim(0, 105)
    plt.xlabel("Student Name")
    plt.ylabel("Marks (out of 100)")
    plt.title("Student Marks (Green = Safe | Red = At Risk)")
    plt.xticks(rotation=25, ha="right")

    for bar, score in zip(bars, marks):
        plt.text(bar.get_x() + bar.get_width() / 2, score + 1.5, f"{score:.0f}", ha="center", va="bottom")

    plt.tight_layout()
    plt.show()


# --- UPDATED: Added update_student() and delete_student() ---
def update_student():
    if not os.path.isfile(FILE_NAME):
        print("\nNo student records found yet.")
        return

    target = input("\nEnter exact student name to update: ").strip().lower()
    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    updated = False
    for row in records:
        if row["Name"].lower() == target:
            try:
                new_marks = float(input(f"Enter new marks for {row['Name']} (current: {row['Marks']}): "))
                if not (0 <= new_marks <= 100):
                    print("Marks must be between 0 and 100.")
                    return

                new_attendance = float(input(f"Enter new attendance % (current: {row['Attendance']}): "))
                if not (0 <= new_attendance <= 100):
                    print("Attendance must be between 0 and 100.")
                    return
            except ValueError:
                print("Invalid input! Please enter numbers.")
                return

            row["Marks"] = str(new_marks)
            row["Attendance"] = str(new_attendance)
            row["Grade"] = calculate_grade(new_marks)
            row["Status"] = "At Risk" if new_attendance < 75 else "Safe"
            updated = True
            break

    if not updated:
        print(f"No student found with exact name '{target}'.")
        return

    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Marks", "Attendance", "Grade", "Status"])
        writer.writeheader()
        writer.writerows(records)

    print("Student record updated!")


def delete_student():
    if not os.path.isfile(FILE_NAME):
        print("\nNo student records found yet.")
        return

    target = input("\nEnter exact student name to delete: ").strip().lower()
    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    new_records = [row for row in records if row["Name"].lower() != target]

    if len(new_records) == len(records):
        print(f"No student found with exact name '{target}'.")
        return

    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Marks", "Attendance", "Grade", "Status"])
        writer.writeheader()
        writer.writerows(new_records)

    print("Student record deleted!")
# --- END UPDATED ---


def main():
    while True:
        print("\n=== Student Data Tracker ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Show Class Summary")
        print("4. Search Student")
        print("5. Show Performance Chart")
        print("6. Update Student")                            # <-- UPDATED
        print("7. Delete Student")                            # <-- UPDATED
        print("8. Exit")                                      # <-- UPDATED
        choice = input("Choose an option (1-8): ").strip()    # <-- UPDATED

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            search_student()
        elif choice == "5":
            show_chart()
        elif choice == "6":                                   # <-- UPDATED
            update_student()                                  # <-- UPDATED
        elif choice == "7":                                   # <-- UPDATED
            delete_student()                                  # <-- UPDATED
        elif choice == "8":                                   # <-- UPDATED
            print("Goodbye!")
            break
        else:
            print("Please enter a valid option (1-8).")       # <-- UPDATED


if __name__ == "__main__":
    main()