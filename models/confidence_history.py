from dataclasses import dataclass
from typing import List


@dataclass
class ConfidenceSnapshot:
    """
    Represents confidence after one Bayesian update.
    """

    signal: str

    probability_before: float

    probability_after: float

    explanation: str


class ConfidenceHistory:

    def __init__(self):

        self.snapshots: List[ConfidenceSnapshot] = []

    def add(
        self,
        signal: str,
        before: float,
        after: float,
        explanation: str
    ):

        self.snapshots.append(

            ConfidenceSnapshot(

                signal=signal,

                probability_before=before,

                probability_after=after,

                explanation=explanation

            )

        )

    def get_history(self):

        return self.snapshots