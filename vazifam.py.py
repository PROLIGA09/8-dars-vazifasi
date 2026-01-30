from abc import ABC, abstractmethod
class Exam(ABC):
    def __init__(self, name, exam):
        self.__name = name
        self.__exam = exam
        self.__score = 0

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if type(value) is str:
            self.__name = value
        else:
            print("nimadur nito")
            raise TypeError("nimadur nito")

    @name.deleter
    def name(self):
        del self.__name

    @property
    def exam(self):
        return self.__exam

    @exam.setter
    def exam(self, value):
        if type(value) is str:
            self.__exam = value
        else:
            print("nimadur nito")
            raise ValueError(f"nimadur nito!!!")

    @exam.deleter
    def exam(self):
        del self.__exam

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        if 60 <= value <= 100:
            self.__score = value
        else:
            raise ValueError("balingiz 60 tan bolsihi kerak 100 bolsa yanayam yaxshi!!!")

    @abstractmethod
    def calculate_grade(self):
        pass


class MathExam(Exam):
    def __init__(self, name, exam, correct_answers, total_questions):
        super().__init__(name, exam)
        self.correct_answers = correct_answers
        self.total_questions = total_questions

    def calculate_grade(self):
        rp = (self.correct_answers / self.total_questions) * 100
        return rp


class PhysicsExam(Exam):
    def __init__(self, name, exam, lab_score, theory_score):
        super().__init__(name, exam)
        self.lab_score = lab_score
        self.theory_score = theory_score

    def calculate_grade(self):
        rpp = self.lab_score * 0.3 + self.theory_score * 0.7
        return rpp


class EnglishExam(Exam):
    def __init__(self, name, exam, reading, writing, speaking, listening):
        super().__init__(name, exam)
        self.reading = reading
        self.writing = writing
        self.speaking = speaking
        self.listening = listening

    def calculate_grade(self):
        rpp = self.reading * 0.25 + self.writing * 0.25 + self.speaking * 0.25 + self.listening * 0.25
        return rpp