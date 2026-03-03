import dspy
from tasks.base_task import BaseTask
from signatures.sentiment import SentimentProgram


class SentimentTask(BaseTask):

    def __init__(self):
        self.trainset = [
            dspy.Example(text="I love this movie",
                         label="positive").with_inputs("text"),
            dspy.Example(text="This product is amazing",
                         label="positive").with_inputs("text"),
            dspy.Example(text="Absolutely fantastic experience",
                         label="positive").with_inputs("text"),
            dspy.Example(text="Highly recommend this",
                         label="positive").with_inputs("text"),
            dspy.Example(text="Superb quality",
                         label="positive").with_inputs("text"),

            dspy.Example(text="I hate this",
                         label="negative").with_inputs("text"),
            dspy.Example(text="Worst experience ever",
                         label="negative").with_inputs("text"),
            dspy.Example(text="Completely disappointed",
                         label="negative").with_inputs("text"),
            dspy.Example(text="Not worth the money",
                         label="negative").with_inputs("text"),
            dspy.Example(text="Very bad quality",
                         label="negative").with_inputs("text"),

            dspy.Example(text="It was okay, nothing special",
                         label="negative").with_inputs("text"),
            dspy.Example(text="Not bad at all",
                         label="positive").with_inputs("text"),
            dspy.Example(text="I thought it would be better",
                         label="negative").with_inputs("text"),
            dspy.Example(text="It started slow but I ended up loving it",
                         label="positive").with_inputs("text"),
            dspy.Example(text="I guess it works",
                         label="positive").with_inputs("text"),
            dspy.Example(text="Could have been worse",
                         label="positive").with_inputs("text"),
            dspy.Example(text="I wanted to like it",
                         label="negative").with_inputs("text"),
            dspy.Example(text="The design is nice but performance is poor",
                         label="negative").with_inputs("text"),
            dspy.Example(text="It's not perfect, but I'm satisfied",
                         label="positive").with_inputs("text"),
            dspy.Example(text="The movie started strong but lost momentum",
                         label="negative").with_inputs("text"),
        ]

    # Required by BaseTask
    def get_program(self):
        return SentimentProgram()

    def get_trainset(self):
        return self.trainset

    def get_metric(self):
        def accuracy_metric(example, prediction, trace=None):
            return prediction.label.strip().lower() == example.label.strip().lower()
        return accuracy_metric

    def get_name(self):
        return "Sentiment"
