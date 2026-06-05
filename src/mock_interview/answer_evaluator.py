class AnswerEvaluator:

    def evaluate_answer(self, question, answer):

        if not answer:
            return {"score": 0, "feedback": "No answer"}

        words = len(answer.split())

        if words < 10:
            return {"score": 30, "feedback": "Too short"}

        elif words < 30:
            return {"score": 60, "feedback": "Average"}

        else:
            return {"score": 90, "feedback": "Good"}