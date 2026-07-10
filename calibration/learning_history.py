from dataclasses import dataclass
from typing import List


@dataclass
class WeightUpdate:

    source: str

    old_weight: float

    new_weight: float

    contribution: float

    review_passed: bool


class LearningHistory:

    def __init__(self):

        self.history: List[WeightUpdate] = []

    def add(self, update: WeightUpdate):

        self.history.append(update)

    def get_history(self):

        return self.history