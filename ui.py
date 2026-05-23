from tkinter import * # Imports all classes and methods from the tkinter GUI library
from quiz_brain import QuizBrain # Imports the QuizBrain class to handle logic within the UI

THEME_COLOR = "#375362"          # A constant holding the hex code for the background theme color

class QuizInterface:             # Defines the main UI class for the quiz application

    def __init__(self, quiz_brain: QuizBrain): # Initializes the UI, expecting a QuizBrain object as an argument
        self.quiz = quiz_brain                 # Saves the passed QuizBrain object as an attribute so we can use its methods
        self.window = Tk()                     # Creates the main application window
        self.window.title("Quizzler")          # Sets the title of the application window
        self.window.config(padx=20, pady=20, bg=THEME_COLOR) # Adds padding around the window and sets the background color

        # Creates a text label to display the score, styling it with white text and the theme background
        self.score_label = Label(text="Score: 0", fg="white", bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1) # Places the score label in the top right corner of the grid

        # Creates a canvas area (the white box) to display the question text
        self.canvas = Canvas(width=300, height=250, bg="white")
        # Adds text to the center of the canvas. width=280 ensures the text wraps and doesn't run off the edges
        self.question_text = self.canvas.create_text(
            150, 125,
            width=280,
            text="Some Question Text",
            fill=THEME_COLOR,
            font=("Arial", 20, "italic")
        )
        # Places the canvas in the grid, spanning across both columns
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        # Loads the green checkmark image file for the True button
        true_image = PhotoImage(file="images/true.png")
        # Creates the True button, removes the border, and links it to the true_pressed method when clicked
        self.true_button = Button(image=true_image, highlightthickness=0, command=self.true_pressed)
        self.true_button.grid(row=2, column=0) # Places the True button on the bottom left of the grid

        # Loads the red cross image file for the False button
        false_image = PhotoImage(file="images/false.png")
        # Creates the False button, removes the border, and links it to the false_pressed method when clicked
        self.false_button = Button(image=false_image, highlightthickness=0, command=self.false_pressed)
        self.false_button.grid(row=2, column=1) # Places the False button on the bottom right of the grid

        self.get_next_question() # Calls the method immediately to fetch the very first question upon startup

        self.window.mainloop()   # Keeps the application window open and listening for user interactions

    def get_next_question(self): # Method to update the screen with the next question
        self.canvas.config(bg="white") # Resets the canvas background back to white (in case it was red/green)

        if self.quiz.still_has_questions(): # Checks if there are any questions left in the list
            self.score_label.config(text=f"Score: {self.quiz.score}") # Updates the score label text
            q_text = self.quiz.next_question() # Fetches the new formatted question text from QuizBrain
            self.canvas.itemconfig(self.question_text, text=q_text) # Updates the canvas text with the new question
        else: # If there are no questions left
            self.canvas.itemconfig(self.question_text, text="You've reached the end of the quiz.") # Shows end message
            self.true_button.config(state="disabled")  # Disables the True button so it can't be clicked anymore
            self.false_button.config(state="disabled") # Disables the False button so it can't be clicked anymore

    def true_pressed(self): # Method triggered when the True button is clicked
        # Passes "True" to QuizBrain to check, gets back a boolean, and passes that boolean to give_feedback
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self): # Method triggered when the False button is clicked
        # Passes "False" to QuizBrain to check, gets back a boolean
        is_right = self.quiz.check_answer("False")
        # Passes the boolean result to the give_feedback method
        self.give_feedback(is_right)

    def give_feedback(self, is_right): # Method to visually show the user if they were right or wrong
        if is_right:                           # If the user answered correctly
            self.canvas.config(bg="green")     # Change the canvas background to green
        else:                                  # If the user answered incorrectly
            self.canvas.config(bg="red")       # Change the canvas background to red

        # Pauses the UI for 1000 milliseconds (1 second), then automatically triggers get_next_question
        self.window.after(1000, self.get_next_question)