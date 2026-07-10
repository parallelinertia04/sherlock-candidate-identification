from config.source_weights import SOURCE_WEIGHTS
from models.decision import Decision


class OnlineCalibrator:
    """
    Learns from reviewed decisions.

    Sources that contributed more to an
    incorrect decision receive larger updates.
    """

    LEARNING_RATE = 0.02

    MIN_WEIGHT = 0.50

    MAX_WEIGHT = 1.00

    def calibrate(
        self,
        decision: Decision,
        review_passed: bool
    ):

        total = sum(

            evidence.weighted_contribution

            for evidence in decision.supporting_evidence

        )

        if total == 0:
            return

        updated_sources = set()

        for evidence in decision.supporting_evidence:

            source = evidence.source

            if source in updated_sources:
                continue

            updated_sources.add(source)

            contribution_fraction = (

                evidence.weighted_contribution

                / total

            )

            adjustment = (

                self.LEARNING_RATE

                * contribution_fraction

            )

            if not review_passed:
                adjustment *= -1

            current = SOURCE_WEIGHTS[source]

            current += adjustment

            current = max(

                self.MIN_WEIGHT,

                min(

                    self.MAX_WEIGHT,

                    current

                )

            )

            SOURCE_WEIGHTS[source] = current

    def get_weights(self):

        return SOURCE_WEIGHTS