import requests
import random
import html

apiurl = "https://opentdb.com/api.php?amount=10&category=20&difficulty=easy&type=multiple"

def setup():
    response = requests.get(apiurl)
    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0 and data["results"]:
            return data["results"]
    return None

def quiz():
    questions = setup()
    if not questions:
        print("Oh No! Failed to fetch questions ):")
        return
    score = 000000
    print("Hi, Welcome to our trivia quiz")
    for i, q in enumerate(questions, 1):
        question = html.unescape(q["question"])
        answerc = html.unescape(q["correct_answer"])
        incorrects = [html.unescape(a)for a in q["incorrect_answers"]]
        options = incorrects + [answerc]
        random.shuffle(options)
        print(f"Question {i}: {question}")
        for idx, option in enumerate(options, 1):
            print(f"{idx}.{option}")
        while True:
            try:
                answery = int(input("Please enter your answer (1-4): "))
                if 1 <= answery <= 4:
                    break
            except ValueError:
                pass
            print("Invalid input")
        if options[answery - 1] == answerc:
            print("Correct!")
            score += 1
        else:
            print("Incorrect ):\nThe correct answer was:",answerc)

    print("Final score:",score)
    print(f"Your percentage is: {(score/len(questions))*100}%")
quiz()