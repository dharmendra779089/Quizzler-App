import html  # Imports the html module to unescape HTML entities (like &quot; into ")

class QuizBrain:  # Defines the QuizBrain class which handles the logic and state of the quiz

    def __init__(self, q_list):            # Initializes the quiz logic with a list of Question objects
        self.question_number = 0           # Sets the starting question number tracker to 0
        self.score = 0                     # Sets the starting score to 0
        self.question_list = q_list        # Stores the passed-in list of questions into an attribute
        self.current_question = None       # Initializes an empty attribute to hold the current question object

    def still_has_questions(self):         # Method to check if we have reached the end of the question list
        # Returns True if the current question number is less than the total number of questions, False otherwise
        return self.question_number < len(self.question_list)

    def next_question(self):               # Method to fetch and format the next question
        # Retrieves the question object at the current index from the question list
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1          # Increments the question number tracker by 1
        # Cleans up the question text to remove weird HTML characters (like &#039; to ')
        q_text = html.unescape(self.current_question.text)
        # Returns the formatted string containing the question number and the cleaned question text
        return f"Q.{self.question_number}: {q_text}"

    def check_answer(self, user_answer):   # Method to verify if the user's answer matches the correct answer
        correct_answer = self.current_question.answer  # Extracts the actual correct answer from the current question object
        # Compares the user's answer and correct answer in lowercase to avoid case-sensitivity issues
        if user_answer.lower() == correct_answer.lower():
            self.score += 1                # Increases the user's score by 1 if the answer is correct
            return True                    # Returns True back to the UI to indicate a correct guess
        else:
            return False                   # Returns False back to the UI to indicate an incorrect guess