class StrategySelector:

    @staticmethod
    def choose(task, trainset):
        task_name = task.get_name().lower()
        dataset_size = len(trainset)

        # Rule 1: Extraction tasks → use COPRO
        if "extraction" in task_name:
            return "copro"

        # Rule 2: Very small datasets → use Bootstrap
        if dataset_size < 10:
            return "bootstrap"

        # Default
        return "copro"