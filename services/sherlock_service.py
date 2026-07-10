from pipeline.orchestrator import SherlockPipeline

from calibration.calibration_manager import CalibrationManager


class SherlockService:
    """
    High-level service that coordinates
    inference and post-inference learning.
    """

    def __init__(self):

        self.pipeline = SherlockPipeline()

        self.calibration = CalibrationManager()

    def process_meeting(
        self,
        meeting,
        actual_candidate_id=None
    ):

        result = self.pipeline.run(meeting)

        decision = result.decision

        if actual_candidate_id is not None:

            review_passed = self.calibration.process_feedback(

                decision,

                actual_candidate_id

            )

        else:

            review_passed = None

        return {

            "decision": decision,

            "states": result.states,

            "timeline": self.pipeline.timeline.get_events(),

            "audit": self.pipeline.audit.get_logs(),

            "weights": self.calibration.calibrator.get_weights(),

            "review_passed": review_passed,

            "conflict": result.conflict,

            "learning_history":
                self.calibration.history.get_history()

        }