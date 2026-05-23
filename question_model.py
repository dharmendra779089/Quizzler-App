class Question:  # Defines a new class blueprint called Question to structure our data

    def __init__(self, q_text, q_answer):  # The initialization method that runs when a new Question object is created
        self.text = q_text                 # Creates an attribute 'text' and assigns it the provided question string (q_text)
        self.answer = q_answer             # Creates an attribute 'answer' and assigns it the provided correct answer (q_answer)