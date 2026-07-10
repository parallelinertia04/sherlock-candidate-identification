from collections import defaultdict

from models.conflict_result import ConflictResult
from models.participant_state import ParticipantState


class ConflictDetector:
    """
    Detects conflicting evidence between participants.

    Conflict occurs when multiple participants have
    similarly strong evidence from different sources.
    """

    CONFLICT_THRESHOLD = 0.10

    def detect(
        self,
        participant_states: dict[str, ParticipantState]
    ) -> ConflictResult:

        if len(participant_states) < 2:

            return ConflictResult(

                has_conflict=False,

                severity=0.0,

                conflicting_sources=[],

                explanation="Only one participant has evidence."

            )

        ranked = sorted(

            participant_states.values(),

            key=lambda state: state.probability,

            reverse=True

        )

        top = ranked[0]

        second = ranked[1]

        difference = abs(

            top.probability - second.probability

        )

        if difference > self.CONFLICT_THRESHOLD:

            return ConflictResult(

                has_conflict=False,

                severity=0.0,

                conflicting_sources=[],

                explanation="No significant conflict detected."

            )

        sources = defaultdict(set)

        for state in [top, second]:

            for evidence in state.evidence_history:

                sources[evidence.source].add(

                    state.participant_id

                )

        conflicting_sources = [

            source

            for source, participants in sources.items()

            if len(participants) > 1

        ]

        severity = 1.0 - difference

        return ConflictResult(

            has_conflict=True,

            severity=round(severity, 3),

            conflicting_sources=conflicting_sources,

            explanation=(
                "Top participants have similar "
                "posterior probabilities."
            )

        )