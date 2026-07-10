from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_silent_observer():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    # Candidate never speaks
    meeting.audio_events = []

    # No transcript available
    meeting.transcript = []

    # Remove screen sharing
    meeting.participant_events = [

        event

        for event in meeting.participant_events

        if event["event"] != "screen_share_start"

    ]

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    assert decision is not None

    # Confidence should be lower than a normal meeting
    assert decision.confidence < 0.90

    # Metadata alone should not fully confirm identity
    assert decision.state in [

        "Likely",

        "Possible",

        "Uncertain"

    ]