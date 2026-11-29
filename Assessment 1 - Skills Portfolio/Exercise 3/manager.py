
import tkinter as tk
from tkinter import messagebox, simpledialog
import os

students = []

file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "A1 - Resources",
    "studentMarks.txt"
)


# Load student records from the file
def loadStudents():
    global students

    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        students = []

        for line in lines[1:]:
            data = line.strip().split(",")

            if len(data) == 6:
                student = {
                    "code": int(data[0]),
                    "name": data[1],
                    "course1": int(data[2]),
                    "course2": int(data[3]),
                    "course3": int(data[4]),
                    "exam": int(data[5])
                }

                students.append(student)

    except FileNotFoundError:
        messagebox.showerror(
            "Error",
            "studentMarks.txt was not found."
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "There is incorrect data in the student file."
        )


# Save student records to the file
def saveStudents():
    with open(file_path, "w") as file:
        file.write(str(len(students)) + "\n")

        for student in students:
            line = (
                str(student["code"]) + "," +
                student["name"] + "," +
                str(student["course1"]) + "," +
                str(student["course2"]) + "," +
                str(student["course3"]) + "," +
                str(student["exam"]) + "\n"
            )

            file.write(line)


# Calculate the total coursework mark
def courseworkTotal(student):
    return (
        student["course1"] +
        student["course2"] +
        student["course3"]
    )


# Calculate the overall percentage
def getPercentage(student):
    total = courseworkTotal(student) + student["exam"]
    return (total / 160) * 100


# Find the student's grade
def getGrade(percentage):
    if percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


# Display one student record
def displayStudent(student):
    coursework = courseworkTotal(student)
    percentage = getPercentage(student)
    grade = getGrade(percentage)

    result = (
        "Student Name: " + student["name"] + "\n" +
        "Student Number: " + str(student["code"]) + "\n" +
        "Coursework Mark: " + str(coursework) + "/60\n" +
        "Exam Mark: " + str(student["exam"]) + "/100\n" +
        "Overall Percentage: " + format(percentage, ".2f") + "%\n" +
        "Grade: " + grade + "\n" +
        "----------------------------------------\n"
    )

    return result


# View all student records
def viewAllStudents():
    output.delete("1.0", tk.END)

    if len(students) == 0:
        output.insert(tk.END, "No student records found.")
        return

    total_percentage = 0

    for student in students:
        output.insert(tk.END, displayStudent(student))
        total_percentage += getPercentage(student)

    average = total_percentage / len(students)

    output.insert(
        tk.END,
        "\nNumber of students: " + str(len(students)) +
        "\nAverage percentage: " + format(average, ".2f") + "%"
    )


# Find a student using their student number
def findStudent():
    code = simpledialog.askinteger(
        "Find Student",
        "Enter the student number:"
    )

    if code is None:
        return None

    for student in students:
        if student["code"] == code:
            return student

    messagebox.showerror("Error", "Student not found.")
    return None


# View an individual student record
def viewIndividual():
    student = findStudent()

    if student is not None:
        output.delete("1.0", tk.END)
        output.insert(tk.END, displayStudent(student))


# Show the student with the highest overall mark
def highestStudent():
    if len(students) == 0:
        messagebox.showinfo("Information", "No student records found.")
        return

    student = max(students, key=getPercentage)

    output.delete("1.0", tk.END)
    output.insert(tk.END, "Student with the highest mark:\n\n")
    output.insert(tk.END, displayStudent(student))


# Show the student with the lowest overall mark
def lowestStudent():
    if len(students) == 0:
        messagebox.showinfo("Information", "No student records found.")
        return

    student = min(students, key=getPercentage)

    output.delete("1.0", tk.END)
    output.insert(tk.END, "Student with the lowest mark:\n\n")
    output.insert(tk.END, displayStudent(student))


# Sort student records
def sortStudents():
    if len(students) == 0:
        messagebox.showinfo("Information", "No student records found.")
        return

    ascending = messagebox.askyesno(
        "Sort Students",
        "Sort in ascending order?\nYes = Lowest to highest\nNo = Highest to lowest"
    )

    students.sort(
        key=getPercentage,
        reverse=not ascending
    )

    viewAllStudents()


# Ask for a valid mark
def askMark(title, question, maximum):
    while True:
        mark = simpledialog.askinteger(title, question)

        if mark is None:
            return None

        if 0 <= mark <= maximum:
            return mark

        messagebox.showerror(
            "Invalid Mark",
            "Enter a mark between 0 and " + str(maximum) + "."
        )


# Add a new student record
def addStudent():
    code = simpledialog.askinteger(
        "Add Student",
        "Enter student number (1000-9999):"
    )

    if code is None:
        return

    if code < 1000 or code > 9999:
        messagebox.showerror("Error", "Student number must be between 1000 and 9999.")
        return

    for student in students:
        if student["code"] == code:
            messagebox.showerror("Error", "This student number already exists.")
            return

    name = simpledialog.askstring("Add Student", "Enter student name:")

    if name is None or name.strip() == "":
        return

    course1 = askMark("Coursework 1", "Enter first coursework mark (0-20):", 20)
    if course1 is None:
        return

    course2 = askMark("Coursework 2", "Enter second coursework mark (0-20):", 20)
    if course2 is None:
        return

    course3 = askMark("Coursework 3", "Enter third coursework mark (0-20):", 20)
    if course3 is None:
        return

    exam = askMark("Exam", "Enter examination mark (0-100):", 100)
    if exam is None:
        return

    student = {
        "code": code,
        "name": name.strip(),
        "course1": course1,
        "course2": course2,
        "course3": course3,
        "exam": exam
    }

    students.append(student)
    saveStudents()

    messagebox.showinfo("Success", "Student added successfully.")
    viewAllStudents()


# Delete a student record
def deleteStudent():
    student = findStudent()

    if student is None:
        return

    confirm = messagebox.askyesno(
        "Delete Student",
        "Are you sure you want to delete " + student["name"] + "?"
    )

    if confirm:
        students.remove(student)
        saveStudents()

        messagebox.showinfo("Success", "Student deleted successfully.")
        viewAllStudents()


# Update a student record
def updateStudent():
    student = findStudent()

    if student is None:
        return

    choice = simpledialog.askinteger(
        "Update Student",
        "Choose what you want to update:\n\n"
        "1. Student number\n"
        "2. Student name\n"
        "3. First coursework mark\n"
        "4. Second coursework mark\n"
        "5. Third coursework mark\n"
        "6. Exam mark"
    )

    if choice is None:
        return

    if choice == 1:
        new_code = simpledialog.askinteger(
            "Update Student",
            "Enter the new student number:"
        )

        if new_code is None:
            return

        if new_code < 1000 or new_code > 9999:
            messagebox.showerror("Error", "Student number must be between 1000 and 9999.")
            return

        for other in students:
            if other != student and other["code"] == new_code:
                messagebox.showerror("Error", "This student number already exists.")
                return

        student["code"] = new_code

    elif choice == 2:
        new_name = simpledialog.askstring(
            "Update Student",
            "Enter the new student name:"
        )

        if new_name is None or new_name.strip() == "":
            return

        student["name"] = new_name.strip()

    elif choice == 3:
        mark = askMark("Update Mark", "Enter first coursework mark:", 20)
        if mark is None:
            return
        student["course1"] = mark

    elif choice == 4:
        mark = askMark("Update Mark", "Enter second coursework mark:", 20)
        if mark is None:
            return
        student["course2"] = mark

    elif choice == 5:
        mark = askMark("Update Mark", "Enter third coursework mark:", 20)
        if mark is None:
            return
        student["course3"] = mark

    elif choice == 6:
        mark = askMark("Update Mark", "Enter examination mark:", 100)
        if mark is None:
            return
        student["exam"] = mark

    else:
        messagebox.showerror("Error", "Please choose a number between 1 and 6.")
        return

    saveStudents()

    messagebox.showinfo("Success", "Student record updated successfully.")
    viewAllStudents()


# Create the main window
window = tk.Tk()
window.title("Student Manager")
window.geometry("750x650")

title_label = tk.Label(
    window,
    text="Student Manager",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=10)

# Create menu buttons
menu_frame = tk.Frame(window)
menu_frame.pack(pady=10)

tk.Button(
    menu_frame,
    text="1. View All Students",
    width=25,
    command=viewAllStudents
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="2. View Individual Student",
    width=25,
    command=viewIndividual
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="3. Highest Mark",
    width=25,
    command=highestStudent
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="4. Lowest Mark",
    width=25,
    command=lowestStudent
).grid(row=1, column=1, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="5. Sort Students",
    width=25,
    command=sortStudents
).grid(row=2, column=0, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="6. Add Student",
    width=25,
    command=addStudent
).grid(row=2, column=1, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="7. Delete Student",
    width=25,
    command=deleteStudent
).grid(row=3, column=0, padx=5, pady=5)

tk.Button(
    menu_frame,
    text="8. Update Student",
    width=25,
    command=updateStudent
).grid(row=3, column=1, padx=5, pady=5)

# Display area for student information
output = tk.Text(
    window,
    width=85,
    height=22,
    font=("Arial", 10)
)
output.pack(padx=10, pady=10)

# Quit button
quit_button = tk.Button(
    window,
    text="Quit",
    width=20,
    command=window.destroy
)
quit_button.pack(pady=10)

# Load the records and start the application
loadStudents()
window.mainloop()
