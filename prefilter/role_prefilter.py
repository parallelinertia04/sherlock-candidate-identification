from models.meeting import Meeting
from models.participant import Participant


class RolePrefilter:

    def filter_candidates(self, meeting: Meeting) -> list[Participant]:

        interviewers = meeting.metadata.get(
            "interviewer_names",
            []
        )

        remaining = []

        for participant in meeting.participants:

            if participant.display_name not in interviewers:

                remaining.append(participant)

        return remaining