from calibration.online_calibrator import OnlineCalibrator
from calibration.learning_history import (
    LearningHistory,
    WeightUpdate
)
from review.human_review import HumanReview


class CalibrationManager:
    """
    Coordinates post-decision learning.

    Responsibilities:
        - Human verification
        - Online calibration
        - Audit trail of weight updates
    """

    def __init__(self):

        self.reviewer = HumanReview()

        self.calibrator = OnlineCalibrator()

        self.history = LearningHistory()

    def process_feedback(
        self,
        decision,
        actual_candidate_id
    ):

        review_passed = self.reviewer.review(
            decision,
            actual_candidate_id
        )

        old_weights = self.calibrator.get_weights().copy()

        self.calibrator.calibrate(
            decision,
            review_passed
        )

        new_weights = self.calibrator.get_weights()

        updated_sources = set()

        for evidence in decision.supporting_evidence:

            source = evidence.source

            if source in updated_sources:
                continue

            updated_sources.add(source)

            self.history.add(

                WeightUpdate(

                    source=source,

                    old_weight=old_weights[source],

                    new_weight=new_weights[source],

                    contribution=evidence.weighted_contribution,

                    review_passed=review_passed

                )

            )

        return review_passed