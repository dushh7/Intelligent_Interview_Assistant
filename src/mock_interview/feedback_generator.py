class FeedbackGenerator:

    def generate(self, score):

        if score > 80:
            return "Excellent performance"
        elif score > 50:
            return "Good, improve clarity"
        return "Needs improvement"