class Exam:
    def __init__(self, score=0):
        self._score = 0 
        self.score = score
    @property
    def score(self):
        return self._score
    
    @score.setter
    def score(self, value):
        if value < 0:
            self._score = 0 
        elif value > 100:
            self._score = 100
        else:
            self._score = value 
                
val = int(input())
exam = Exam()
exam.score = val 
print(exam.score)