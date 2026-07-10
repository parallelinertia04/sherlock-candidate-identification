from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def test_missing_metadata():

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    meeting.metadata = {}

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    assert decision.participant_id == "P0001"

    print("\nPASS : Missing Metadata")