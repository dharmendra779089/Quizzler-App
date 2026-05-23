import requests  # Imports the requests library to make HTTP API calls over the internet

# Sends a GET request to the Open Trivia DB to fetch 10 boolean (True/False) questions from category 18 (Computer Science)
# The .json() method parses the response, and ["results"] extracts just the list of question dictionaries
question_data = requests.get("https://opentdb.com/api.php?amount=10&category=18&type=boolean").json()["results"]