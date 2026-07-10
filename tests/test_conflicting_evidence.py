from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_conflicting_evidence():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    # ---------------------------------------------------
    # Metadata still points to Alice
    # ---------------------------------------------------

    meeting.metadata["candidate_name"] = "Alice"

    # ---------------------------------------------------
    # Transcript now points to Bob
    # ---------------------------------------------------

    meeting.transcript = [

        {
            "participant_id": meeting.participants[1].stable_id,
            "speaker": "Bob",
            "text": "Hi, I'm Bob.",
            "timestamp": meeting.transcript[0]["timestamp"]
        }

    ]

    # ---------------------------------------------------
    # Bob dominates conversation
    # ---------------------------------------------------

    meeting.audio_events = [

        {
            "participant_id": meeting.participants[1].stable_id,
            "display_name": "Bob",
            "duration": 520,
            "speaking_ratio": 0.82,
            "timestamp": meeting.audio_events[0]["timestamp"]
        }

    ]

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    conflict = result["conflict"]

    # ---------------------------------------------------
    # Assertions
    # ---------------------------------------------------

    assert conflict.has_conflict is True

    assert conflict.severity > 0

    assert decision is not None

    assert decision.state in [

        "Needs Human Review",

        "Likely",

        "Possible"

    ]