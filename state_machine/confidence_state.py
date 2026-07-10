class ConfidenceStateMachine:
    """
    Assigns human-readable confidence states.

    Decision depends on:
    1. Bayesian probability
    2. Amount of evidence
    3. Whether evidence conflicts
    """

    def classify(
        self,
        probability: float,
        evidence_count: int,
        has_conflict: bool
    ) -> str:

        # Highest priority: conflicting evidence
        if has_conflict:
            return "Needs Human Review"

        # Very little evidence
        if evidence_count <= 1:

            if probability >= 0.90:
                return "Likely"

            return "Uncertain"

        # Moderate evidence
        if evidence_count == 2:

            if probability >= 0.90:
                return "Likely"

            if probability >= 0.70:
                return "Possible"

            return "Uncertain"

        # Strong evidence (3+ independent signals)
        if probability >= 0.95:
            return "Confirmed"

        if probability >= 0.80:
            return "Likely"

        if probability >= 0.60:
            return "Possible"

        return "Uncertain"