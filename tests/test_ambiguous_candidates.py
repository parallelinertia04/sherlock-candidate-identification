from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_multiple_candidates():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    # Alice keeps metadata
    meeting.metadata["candidate_name"] = "Alice"

    # Bob now introduces himself
    meeting.transcript = [

        {
            "participant_id": meeting.participants[1].stable_id,
            "speaker": "Bob",
            "text": "Hi, I'm Bob.",
            "timestamp": meeting.transcript[0]["timestamp"]
        }

    ]

    # Bob dominates speaking
    meeting.audio_events = [

        {
            "participant_id": meeting.participants[1].stable_id,
            "display_name": "Bob",
            "duration": 480,
            "speaking_ratio": 0.75,
            "timestamp": meeting.audio_events[0]["timestamp"]
        }

    ]

    # Alice still shares screen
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

    conflict = result["conflict"]

    assert decision is not None

    assert conflict.has_conflict

    assert decision.state in [

        "Needs Human Review",

        "Likely",

        "Possible"

    ]