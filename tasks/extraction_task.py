import dspy
from tasks.base_task import BaseTask


class ExtractionSignature(dspy.Signature):
    """Extract name, city, and company."""
    text: str = dspy.InputField()
    name: str = dspy.OutputField()
    city: str = dspy.OutputField()
    company: str = dspy.OutputField()


class ExtractionProgram(dspy.Module):
    def __init__(self):
        super().__init__()
        self.predict = dspy.Predict(ExtractionSignature)

    def forward(self, text):
        return self.predict(text=text)


class ExtractionTask(BaseTask):

    def __init__(self):
        self.trainset = [
            dspy.Example(
                text="John lives in Mumbai and works at TCS.",
                name="John",
                city="Mumbai",
                company="TCS"
            ).with_inputs("text"),

            dspy.Example(
                text="Priya is based in Delhi and employed by Infosys.",
                name="Priya",
                city="Delhi",
                company="Infosys"
            ).with_inputs("text"),

            dspy.Example(
                text="Rahul works at Google and lives in Bangalore.",
                name="Rahul",
                city="Bangalore",
                company="Google"
            ).with_inputs("text"),
        ]

    def get_program(self):
        return ExtractionProgram()

    def get_trainset(self):
        return self.trainset

    def get_metric(self):
        def extraction_metric(example, prediction, trace=None):
            return (
                prediction.name.strip().lower() == example.name.lower()
                and prediction.city.strip().lower() == example.city.lower()
                and prediction.company.strip().lower() == example.company.lower()
            )
        return extraction_metric

    def get_name(self):
        return "Extraction"
