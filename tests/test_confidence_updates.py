from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_confidence_updates():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    history = decision.confidence_history

    # ----------------------------------------
    # Confidence should increase over time
    # ----------------------------------------

    assert len(history) >= 4

    previous = 0.0

    for step in history:

        assert step.probability_after >= previous

        previous = step.probability_after

    # ----------------------------------------
    # Final confidence should be high
    # ----------------------------------------

    assert decision.confidence > 0.95