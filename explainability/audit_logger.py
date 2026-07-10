class AuditLogger:
    """
    Stores explainability logs for
    later review.
    """

    def __init__(self):

        self.logs = []

    def log(self, message: str):

        self.logs.append(message)

    def get_logs(self):

        return self.logs