
import tkinter as tk
import random

score = 0
question_number = 0
attempts = 0
correct_answer = 0

minimum = 1
maximum = 9

# Create the main window
window = tk.Tk()
window.title("Maths Quiz")
window.geometry("400x400")
window.resizable(False, False)


# Clear the window
def clearWindow():
    for widget in window.winfo_children():
        widget.destroy()


# Display the difficulty menu
def displayMenu():
    clearWindow()

    title = tk.Label(window, text="MATHS QUIZ",
                     font=("Arial", 20, "bold"))
    title.pack(pady=20)

    instruction = tk.Label(
        window,
        text="Choose Difficulty Level:",
        font=("Arial", 12)
    )
    instruction.pack(pady=10)

    tk.Button(
        window, text="Easy", width=20,
        command=lambda: startGame(1, 9)
    ).pack(pady=5)

    tk.Button(
        window, text="Moderate", width=20,
        command=lambda: startGame(10, 99)
    ).pack(pady=5)

    tk.Button(
        window, text="Advanced", width=20,
        command=lambda: startGame(1000, 9999)
    ).pack(pady=5)


# Generate random numbers
def randomInt(minValue, maxValue):
    return random.randint(minValue, maxValue)


# Choose addition or subtraction
def decideOperation():
    return random.choice(["+", "-"])


# Start the quiz
def startGame(minValue, maxValue):
    global score, question_number, minimum, maximum
    global questionLabel, answerEntry
    global feedbackLabel, scoreLabel, submitButton

    score = 0
    question_number = 0

    minimum = minValue
    maximum = maxValue

    clearWindow()

    questionLabel = tk.Label(
        window, text="",
        font=("Arial", 18, "bold")
    )
    questionLabel.pack(pady=25)

    answerEntry = tk.Entry(
        window, font=("Arial", 14),
        justify="center"
    )
    answerEntry.pack(pady=10)

    submitButton = tk.Button(
        window, text="Submit Answer",
        command=checkAnswer
    )
    submitButton.pack(pady=10)

    feedbackLabel = tk.Label(
        window, text="",
        font=("Arial", 11)
    )
    feedbackLabel.pack(pady=10)

    scoreLabel = tk.Label(
        window, text="Score: 0",
        font=("Arial", 12)
    )
    scoreLabel.pack(pady=10)

    displayProblem()


# Display a question
def displayProblem():
    global correct_answer, attempts, question_number

    question_number += 1
    attempts = 0

    number1 = randomInt(minimum, maximum)
    number2 = randomInt(minimum, maximum)

    operation = decideOperation()

    if operation == "+":
        correct_answer = number1 + number2
    else:
        correct_answer = number1 - number2

    questionLabel.config(
        text=f"Question {question_number}/10\n\n"
             f"{number1} {operation} {number2} ="
    )

    answerEntry.config(state="normal")
    answerEntry.delete(0, tk.END)

    feedbackLabel.config(text="")

    submitButton.config(
        text="Submit Answer",
        command=checkAnswer,
        state="normal"
    )

    answerEntry.focus()


# Check if the answer is correct
def isCorrect(userAnswer):
    return userAnswer == correct_answer


# Check the user's answer
def checkAnswer():
    global score, attempts

    try:
        userAnswer = int(answerEntry.get())
    except ValueError:
        feedbackLabel.config(
            text="Please enter a valid number.",
            fg="red"
        )
        return

    if isCorrect(userAnswer):

        if attempts == 0:
            score += 10
            feedbackLabel.config(
                text="Correct! You earned 10 points.",
                fg="green"
            )
        else:
            score += 5
            feedbackLabel.config(
                text="Correct! You earned 5 points.",
                fg="green"
            )

        scoreLabel.config(text=f"Score: {score}")

        answerEntry.config(state="disabled")

        if question_number == 10:
            submitButton.config(
                text="Finish Quiz",
                command=displayResults
            )
        else:
            submitButton.config(
                text="Next Question",
                command=nextQuestion
            )

    else:
        attempts += 1

        if attempts == 1:
            feedbackLabel.config(
                text="Wrong answer! Try again.",
                fg="red"
            )
            answerEntry.delete(0, tk.END)

        else:
            feedbackLabel.config(
                text=f"Wrong again! Answer: {correct_answer}",
                fg="red"
            )

            answerEntry.config(state="disabled")

            if question_number == 10:
                submitButton.config(
                    text="Finish Quiz",
                    command=displayResults
                )
            else:
                submitButton.config(
                    text="Next Question",
                    command=nextQuestion
                )


# Move to the next question
def nextQuestion():
    displayProblem()


# Display the final results
def displayResults():
    clearWindow()

    if score > 90:
        rank = "A+"
    elif score >= 80:
        rank = "A"
    elif score >= 70:
        rank = "B"
    elif score >= 60:
        rank = "C"
    elif score >= 50:
        rank = "D"
    else:
        rank = "F"

    resultTitle = tk.Label(
        window,
        text="Quiz Completed!",
        font=("Arial", 20, "bold")
    )
    resultTitle.pack(pady=25)

    resultLabel = tk.Label(
        window,
        text=f"Your Score: {score}/100\nYour Rank: {rank}",
        font=("Arial", 16)
    )
    resultLabel.pack(pady=20)

    replayLabel = tk.Label(
        window,
        text="Would you like to play again?",
        font=("Arial", 12)
    )
    replayLabel.pack(pady=10)

    tk.Button(
        window, text="Yes", width=15,
        command=displayMenu
    ).pack(pady=5)

    tk.Button(
        window, text="No", width=15,
        command=window.destroy
    ).pack(pady=5)


# Run the program
displayMenu()

window.mainloop()
