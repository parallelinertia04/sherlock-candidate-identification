from dataclasses import dataclass, field
from typing import List

from models.evidence import Evidence


@dataclass
class Decision:
    """
    Final decision produced by Sherlock.
    """

    participant_id: str

    confidence: float

    state: str

    explanation: List[str]

    # NEW
    supporting_evidence: List[Evidence] = field(default_factory=list)

    confidence_history: list = field(default_factory=list)