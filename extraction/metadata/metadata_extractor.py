from models.meeting import Meeting
from models.evidence import Evidence

from config.signal_config import SIGNAL_CONFIG


class MetadataExtractor:
    """
    Extracts evidence from meeting metadata.
    """

    def extract(self, meeting: Meeting) -> list[Evidence]:

        evidence = []

        config = SIGNAL_CONFIG["candidate_name_match"]

        candidate_name = meeting.metadata.get("candidate_name")

        for participant in meeting.participants:

            matched = (

                    participant.display_name == candidate_name

                    or

                    candidate_name in participant.aliases

            )

            if matched:

                evidence.append(

                    Evidence(

                        participant_id=participant.stable_id,

                        signal="candidate_name_match",

                        confidence=config["confidence"],

                        likelihood_ratio=config["likelihood_ratio"],

                        reliability=config["reliability"],

                        source="metadata",

                        explanation=config["description"],

                        event_timestamp=None
                    )

                )

        return evidence