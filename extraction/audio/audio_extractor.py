from models.meeting import Meeting
from models.evidence import Evidence

from config.signal_config import SIGNAL_CONFIG


class AudioExtractor:
    """
    Extracts evidence from speaking activity.
    """

    def extract(self, meeting: Meeting) -> list[Evidence]:

        evidence = []

        config = SIGNAL_CONFIG["high_speaking_ratio"]

        for event in meeting.audio_events:

            if event["speaking_ratio"] >= 0.60:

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

                            signal="high_speaking_ratio",

                            confidence=config["confidence"],

                            likelihood_ratio=config["likelihood_ratio"],

                            reliability=config["reliability"],

                            source="audio",

                            explanation=config["description"],

                            event_timestamp=event["timestamp"]

                        )

                    )

        return evidence