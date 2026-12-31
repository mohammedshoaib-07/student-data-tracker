# Student Data Tracker

A Python CLI application for managing student academic records with full CRUD functionality, automated grading, attendance-based risk classification, and visual performance analytics.

## Features
- **Full CRUD Operations:** Add, view, search, update, and delete student records stored persistently in `students.csv`.
- **Automated Grading & Risk Status:** Automatically assigns letter grades (`O` to `Fail`) from marks (`0–100`) and flags students with `< 75%` attendance as **At Risk** (`Safe` otherwise).
- **Input Validation:** Prevents invalid or out-of-range numeric entries for marks and attendance.
- **Class Summary:** Calculates total student count, class average marks, and the number of at-risk students.
- **Performance Visualization:** Generates a color-coded Matplotlib bar chart (green = Safe, red = At Risk) displaying each student's score.

## Sample Performance Chart
![Student Marks Performance Chart](sample_chart.png)

## Menu Options
1. Add Student
2. View All Students
3. Show Class Summary
4. Search Student
5. Show Performance Chart
6. Update Student
7. Delete Student
8. Exit

## Tech Stack
- **Language:** Python 3.13
- **Libraries:** `csv`, `os`, `matplotlib`

## How to Run
1. Install Matplotlib:
   ```bash
   pip install matplotlib
   python tracker.py
