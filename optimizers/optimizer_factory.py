import dspy


class OptimizerFactory:

    @staticmethod
    def get_optimizer(name, metric=None):
        if name == "bootstrap":
            return dspy.BootstrapFewShot(metric=metric)
        elif name == "copro":
            return dspy.COPRO(metric=metric)
        else:
            raise ValueError("Unsupported optimizer")
