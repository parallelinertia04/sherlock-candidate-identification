from models.decision import Decision


class HumanReview:
    """
    Simulates reviewer verification.
    """

    def review(
        self,
        decision: Decision,
        actual_candidate_id: str
    ) -> bool:

        if decision is None:
          return False

        return decision.participant_id == actual_candidate_id