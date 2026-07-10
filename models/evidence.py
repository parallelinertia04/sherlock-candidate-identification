from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Evidence:
    """
    Standard evidence produced by every extractor.
    """

    participant_id: str

    signal: str

    confidence: float

    likelihood_ratio: float

    reliability: float

    source: str

    explanation: str

    event_timestamp: Optional[datetime] = None

    # NEW
    weighted_contribution: float = 0.0