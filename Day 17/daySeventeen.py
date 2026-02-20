#Day Seventeen
from question_model import Question
from quiz_brain import QuizBrain
from data import question_data

def questionBank(dataList):
    #Fill all questions from data
    #Into a list of question objects
    bank = []
    for item in dataList:
        q = Question(item["text"], item["answer"])
        bank.append(q)
    return bank
        

if __name__ == "__main__":
    question_bank = questionBank(question_data)
    #print(question_bank)
    brain = QuizBrain(question_bank)
    while(brain.stillHasQuestions()):
        brain.nextQuestion()
    print(f"You've completed the quiz.\nFinal Score: {brain.score}/{len(question_bank)}")