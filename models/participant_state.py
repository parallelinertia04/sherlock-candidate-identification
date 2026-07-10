from dataclasses import dataclass, field
from typing import List
from models.confidence_history import ConfidenceHistory

from models.evidence import Evidence


@dataclass
class ParticipantState:
    """
    Dynamic state maintained for each participant during inference.
    """

    participant_id: str

    probability: float = 0.5

    log_odds: float = 0.0

    confidence_state: str = "Uncertain"

    evidence_history: List[Evidence] = field(default_factory=list)

    conflict: bool = False

    review_required: bool = False
    confidence_history: ConfidenceHistory = field(
      default_factory=ConfidenceHistory)