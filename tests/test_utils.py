from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def run_pipeline(actual_candidate="P0001"):

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id=actual_candidate

    )

    return result