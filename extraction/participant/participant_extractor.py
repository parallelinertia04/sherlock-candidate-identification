from models.meeting import Meeting
from models.evidence import Evidence

from config.signal_config import SIGNAL_CONFIG


class ParticipantExtractor:
    """
    Extracts participant event evidence.
    Uses stable participant IDs.
    """

    def extract(self, meeting: Meeting) -> list[Evidence]:

        evidence = []

        config = SIGNAL_CONFIG["screen_share"]

        for event in meeting.participant_events:

            if event["event"] == "screen_share_start":

                participant = next(

                    (
                        p
                        for p in meeting.participants
                        if p.stable_id == event["participant_id"]
                    ),

                    None

                )

                if participant:

                    evidence.append(

                        Evidence(

                            participant_id=participant.stable_id,

                            signal="screen_share",

                            confidence=config["confidence"],

                            likelihood_ratio=config["likelihood_ratio"],

                            reliability=config["reliability"],

                            source="participant",

                            explanation=config["description"],

                            event_timestamp=event["timestamp"]

                        )

                    )

        return evidence