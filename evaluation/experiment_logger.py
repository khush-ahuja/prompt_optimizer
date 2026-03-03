import json
import os
import time


class ExperimentLogger:

    def __init__(self, filepath="reports/experiments.json"):
        self.filepath = filepath
        self.ensure_file()

    def ensure_file(self):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)

        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump([], f)

    def log(self, data):
        with open(self.filepath, "r") as f:
            history = json.load(f)

        history.append(data)

        with open(self.filepath, "w") as f:
            json.dump(history, f, indent=4)
