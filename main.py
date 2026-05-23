from question_model import Question  # Imports the Question blueprint
from data import question_data       # Imports the raw list of dictionaries downloaded from the API
from quiz_brain import QuizBrain     # Imports the central logic engine
from ui import QuizInterface         # Imports the Graphical User Interface engine

question_bank = []                   # Initializes an empty list to hold our formatted Question objects

for question in question_data:       # Loops through each raw dictionary inside our downloaded API data
    question_text = question["question"]             # Extracts the actual question sentence
    question_answer = question["correct_answer"]     # Extracts the corresponding "True" or "False" answer
    new_question = Question(question_text, question_answer) # Creates a fresh Question object using the extracted data
    question_bank.append(new_question)               # Appends the newly minted Question object into our question_bank list

quiz = QuizBrain(question_bank)      # Creates our QuizBrain logic object, feeding it the complete bank of questions
quiz_ui = QuizInterface(quiz)        # Creates and launches the Graphical UI, feeding it the QuizBrain logic object

# Once the UI window is closed (mainloop ends), these final lines execute
print("You've completed the quiz")                                        # Prints completion message to the console
print(f"Your final score was: {quiz.score}/{quiz.question_number}")       # Prints final score to the console