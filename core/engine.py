import dspy
from llm.ollama_lm import OllamaLM
from dspy.teleprompt import COPRO, BootstrapFewShot


class PromptOptimizationEngine:

    def __init__(self, config):
        self.config = config

        self.lm = OllamaLM(model=config["model"]["name"])
        dspy.settings.configure(lm=self.lm)

    def optimize(self, program, trainset, metric):

        strategy = self.config["optimization"]["strategy"]

        if strategy == "copro":
            optimizer = COPRO(metric=metric)

            compiled_program = optimizer.compile(
                program,
                trainset=trainset,
                eval_kwargs={}
            )

        elif strategy == "bootstrap":
            optimizer = BootstrapFewShot(metric=metric)

            compiled_program = optimizer.compile(
                program,
                trainset=trainset
            )

        else:
            raise ValueError(f"Unknown optimization strategy: {strategy}")

        return compiled_program
