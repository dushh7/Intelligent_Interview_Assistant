from src.mock_interview.answer_evaluator import AnswerEvaluator


class InterviewEngine:

    def __init__(self):
        self.evaluator = AnswerEvaluator()
        self.results = []

    def run(self, question, answer):

        result = self.evaluator.evaluate_answer(question, answer)
        self.results.append(result)

        return result

    def get_score(self):

        if not self.results:
            return 0

        return sum(r["score"] for r in self.results) / len(self.results)