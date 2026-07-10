from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class TimelineEvent:
    """
    Represents a single explainability event in the Sherlock pipeline.
    """

    # Time when the evidence actually occurred
    timestamp: Optional[datetime]

    # Participant affected
    participant_id: str

    # Signal that triggered the Bayesian update
    signal: str

    # Bayesian probability before update
    probability_before: float

    # Bayesian probability after update
    probability_after: float

    # Human-readable explanation
    explanation: str


class EvidenceTimeline:
    """
    Stores a chronological timeline of evidence
    processed during inference.
    """

    def __init__(self):

        self.events: List[TimelineEvent] = []

    def add_event(
        self,
        participant_id: str,
        signal: str,
        probability_before: float,
        probability_after: float,
        explanation: str,
        timestamp: Optional[datetime]
    ):

        event = TimelineEvent(
            timestamp=timestamp,
            participant_id=participant_id,
            signal=signal,
            probability_before=probability_before,
            probability_after=probability_after,
            explanation=explanation
        )

        self.events.append(event)

        # Keep timeline ordered by event time.
        # Metadata events (timestamp=None) appear first.
        self.events.sort(
            key=lambda e: e.timestamp or datetime.min
        )

    def get_events(self) -> List[TimelineEvent]:
        """
        Returns the ordered evidence timeline.
        """
        return self.events

    def clear(self):
        """
        Clears the timeline.
        """
        self.events.clear()