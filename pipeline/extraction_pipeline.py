from models.meeting import Meeting
from models.evidence import Evidence

from extraction.metadata.metadata_extractor import MetadataExtractor
from extraction.audio.audio_extractor import AudioExtractor
from extraction.transcript.transcript_extractor import TranscriptExtractor
from extraction.participant.participant_extractor import ParticipantExtractor


class ExtractionPipeline:
    """
    Runs all extractors and combines their evidence.
    """

    def __init__(self):

        self.metadata = MetadataExtractor()

        self.audio = AudioExtractor()

        self.transcript = TranscriptExtractor()

        self.participant = ParticipantExtractor()

    def run(self, meeting: Meeting) -> list[Evidence]:

        evidence = []

        evidence.extend(
            self.metadata.extract(meeting)
        )

        evidence.extend(
            self.audio.extract(meeting)
        )

        evidence.extend(
            self.transcript.extract(meeting)
        )

        evidence.extend(
            self.participant.extract(meeting)
        )

        return evidence