from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_screen_share():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    # ----------------------------------------
    # Remove every other signal
    # ----------------------------------------

    meeting.audio_events = []

    meeting.transcript = []

    meeting.metadata = {}

    # Keep only screen share event
    meeting.participant_events = [

        event

        for event in meeting.participant_events

        if event["event"] == "screen_share_start"

    ]

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    assert decision is not None

    # Screen share alone should not fully confirm identity

    assert decision.confidence < 0.95

    assert decision.state in [

        "Likely",

        "Possible",

        "Uncertain"

    ]