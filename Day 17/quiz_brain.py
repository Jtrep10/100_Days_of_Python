class QuizBrain:
    def __init__(self, questions):
        self.q_Number = 0
        self.q_list = questions
        self.score = 0
    
    def nextQuestion(self):
        qString = f"Q.{self.q_Number + 1}: {self.q_list[self.q_Number].question} (True/False): "
        userAnswer = input(qString).lower()
        correctAnswer = self.q_list[self.q_Number].answer.lower()
        self.checkAnswer(userAnswer, correctAnswer)
        self.q_Number += 1
    
    def stillHasQuestions(self):
        return self.q_Number < len(self.q_list)
    
    def checkAnswer(self, userAnswer, correctAnswer):
        if (userAnswer == correctAnswer):
            print(f"You got it right!\nCorrect Answer was {correctAnswer}.")
            self.score += 1
        else:
            print(f"That's wrong.\nCorrect Answer was {correctAnswer}.")
        
        print(f"Your score is now: {self.score}/{self.q_Number + 1}.\n\n")