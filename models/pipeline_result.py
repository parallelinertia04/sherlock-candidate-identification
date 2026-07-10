from dataclasses import dataclass

from models.decision import Decision
from models.conflict_result import ConflictResult


@dataclass
class PipelineResult:

    states: dict

    decision: Decision

    conflict: ConflictResult