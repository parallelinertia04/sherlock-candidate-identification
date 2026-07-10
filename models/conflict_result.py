from dataclasses import dataclass, field
from typing import List


@dataclass
class ConflictResult:
    """
    Represents the output of conflict detection.
    """

    has_conflict: bool

    severity: float

    conflicting_sources: List[str] = field(default_factory=list)

    explanation: str = ""