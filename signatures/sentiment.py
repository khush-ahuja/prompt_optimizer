import dspy


class SentimentSignature(dspy.Signature):
    """Sentiment?"""
    text: str = dspy.InputField()
    label: str = dspy.OutputField(desc="positive or negative")


class SentimentProgram(dspy.Module):
    def __init__(self):
        super().__init__()
        self.predict = dspy.Predict(SentimentSignature)

    def forward(self, text):
        return self.predict(text=text)
