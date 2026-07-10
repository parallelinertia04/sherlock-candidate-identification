from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_missing_transcript():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    # ----------------------------------------
    # Simulate transcript failure
    # ----------------------------------------

    meeting.transcript = []

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    assert decision is not None

    # Still should identify the candidate
    assert decision.participant_id == "P0001"

    # Confidence should remain reasonably high
    assert decision.confidence > 0.80

    # Should not require human review
    assert decision.state in [

        "Confirmed",

        "Likely"

    ]