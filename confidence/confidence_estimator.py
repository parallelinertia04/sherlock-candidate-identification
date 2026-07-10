from models.evidence import Evidence

from config.source_weights import SOURCE_WEIGHTS


class ConfidenceEstimator:
    """
    Assign source reliability to evidence.
    """

    def calibrate(
        self,
        evidence: list[Evidence]
    ) -> list[Evidence]:

        for item in evidence:

            item.reliability = SOURCE_WEIGHTS.get(
                item.source,
                0.80
            )

        return evidence