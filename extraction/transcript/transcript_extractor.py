from models.meeting import Meeting
from models.evidence import Evidence

from config.signal_config import SIGNAL_CONFIG


class TranscriptExtractor:
    """
    Extracts semantic evidence from transcripts.
    """

    def extract(self, meeting: Meeting) -> list[Evidence]:

        evidence = []

        config = SIGNAL_CONFIG["self_introduction"]

        for utterance in meeting.transcript:

            text = utterance["text"].lower()

            if "i'm" in text or "i am" in text:

                participant = next(

                (
                    p
                    for p in meeting.participants
                    if p.stable_id == utterance["participant_id"]
                ),

                None

                )

                if participant:

                    evidence.append(

                        Evidence(

                            participant_id=participant.stable_id,

                            signal="self_introduction",

                            confidence=config["confidence"],

                            likelihood_ratio=config["likelihood_ratio"],

                            reliability=config["reliability"],

                            source="transcript",

                            explanation=config["description"],

                            event_timestamp=utterance["timestamp"]

                        )

                    )

        return evidence