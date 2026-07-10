from models.decision import Decision
from models.participant_state import ParticipantState


class DecisionEngine:
    """
    Converts participant states into the final Sherlock decision.
    """

    def make_decision(
        self,
        participant_states: dict[str, ParticipantState]
    ) -> Decision | None:

        if not participant_states:

          return Decision(

            participant_id="UNKNOWN",

            confidence=0.0,

            state="Uncertain",

            explanation=["No evidence available."],

            supporting_evidence=[] )

        winner = max(
            participant_states.values(),
            key=lambda state: state.probability
        )

        explanation = [
            evidence.explanation
            for evidence in winner.evidence_history
        ]

        return Decision(
    participant_id=winner.participant_id,
    confidence=winner.probability,
    state=winner.confidence_state,
    explanation=explanation,
    supporting_evidence=winner.evidence_history,
    confidence_history=winner.confidence_history.get_history()

)