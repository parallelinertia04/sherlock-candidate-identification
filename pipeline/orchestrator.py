from models import evidence, meeting
from models.meeting import Meeting
from models.participant_state import ParticipantState

from explainability.evidence_timeline import EvidenceTimeline
from explainability.audit_logger import AuditLogger
from calibration.online_calibrator import OnlineCalibrator

from models.pipeline_result import PipelineResult
from pipeline.extraction_pipeline import ExtractionPipeline
from decision.decision_engine import DecisionEngine

from confidence.confidence_estimator import ConfidenceEstimator

from fusion.bayesian_engine import BayesianEngine
from fusion.conflict_detector import ConflictDetector

from state_machine.confidence_state import ConfidenceStateMachine


class SherlockPipeline:
    """
    Sherlock Candidate Identification Pipeline

    Flow

    Meeting
        ↓
    Extraction Pipeline
        ↓
    Confidence Calibration
        ↓
    Bayesian Fusion
        ↓
    Conflict Detection
        ↓
    Confidence State Machine
        ↓
    Final Participant States
    """

    def __init__(self):

        # Evidence extraction
        self.extractor = ExtractionPipeline()

        # Confidence calibration
        self.confidence = ConfidenceEstimator()

        # Bayesian inference
        self.bayes = BayesianEngine()

        # Conflict detection
        self.conflict_detector = ConflictDetector()

        # Human-readable confidence states
        self.state_machine = ConfidenceStateMachine()

        self.timeline = EvidenceTimeline()

        self.decision_engine = DecisionEngine()

        self.calibrator = OnlineCalibrator()

        self.audit = AuditLogger()

    def run(self, meeting: Meeting):

        # ------------------------------------
    # Step 1
    # Extract Evidence
    # ------------------------------------

        evidence = self.extractor.run(meeting)

    # ------------------------------------
    # Step 2
    # Confidence Calibration
    # ------------------------------------

        calibrated_evidence = self.confidence.calibrate(evidence)

    # ------------------------------------
    # Step 3
    # Bayesian Evidence Fusion
    # ------------------------------------

        participant_states = {}

        for item in calibrated_evidence:

            if item.participant_id not in participant_states:

                participant_states[item.participant_id] = ParticipantState(
                    participant_id=item.participant_id
                )

            state = participant_states[item.participant_id]

            probability_before = state.probability

            state = self.bayes.update(
                state,
                item
            )

            probability_after = state.probability

            self.timeline.add_event(

                participant_id=item.participant_id,

                signal=item.signal,

                probability_before=probability_before,

                probability_after=probability_after,

                explanation=item.explanation,

                timestamp=item.event_timestamp

            )

            self.audit.log(

                f"{item.participant_id}: {item.signal}"

            )

            participant_states[item.participant_id] = state

    # ------------------------------------
    # Step 4
    # Conflict Detection
    # ------------------------------------

        conflict = self.conflict_detector.detect(
            participant_states
        )

        if conflict.has_conflict:

            self.audit.log(
                f"Conflict Detected | "
                f"Severity={conflict.severity:.3f} | "
                f"Sources={', '.join(conflict.conflicting_sources)}"
            )

            for state in participant_states.values():

                state.conflict = True

                state.review_required = True

    # ------------------------------------
    # Step 5
    # Confidence State Assignment
    # ------------------------------------

        for state in participant_states.values():

            state.confidence_state = (
                self.state_machine.classify(

                probability=state.probability,

                evidence_count=len(state.evidence_history),

                has_conflict=state.conflict))

    # ------------------------------------
    # Step 6
    # Final Decision
    # ------------------------------------

        decision = self.decision_engine.make_decision(
            participant_states
        )

    # ------------------------------------
    # Step 7
    # Return Pipeline Result
    # ------------------------------------

        return PipelineResult(

            states=participant_states,

            decision=decision,

            conflict=conflict

        )