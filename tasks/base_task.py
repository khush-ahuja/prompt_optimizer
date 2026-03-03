class BaseTask:

    def get_program(self):
        raise NotImplementedError

    def get_trainset(self):
        raise NotImplementedError

    def get_metric(self):
        raise NotImplementedError

    def get_name(self):
        raise NotImplementedError
