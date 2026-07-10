from datetime import datetime

from models.meeting import Meeting
from registry.participant_registry import ParticipantRegistry


class MeetingGenerator:
    """
    Generates synthetic meetings for
    Sherlock testing and demo scenarios.
    """

    def __init__(self):

        self.registry = ParticipantRegistry()
    # -------------------------------------------------
    #         # Public Entry Point
    # -------------------------------------------------

    def generate(
        self,
        scenario: str = "normal"
    ) -> Meeting:

        scenarios = {

            "normal": self.generate_normal_meeting,

            "wrong_metadata": self.generate_wrong_metadata,

            "missing_metadata": self.generate_missing_metadata,

            "candidate_renamed": self.generate_candidate_renamed,

            "silent_observer": self.generate_silent_observer,

            "conflicting_evidence": self.generate_conflicting_evidence,

            "ambiguous_candidates": self.generate_ambiguous_candidates,

            "screen_share_only": self.generate_screen_share_only,

            "missing_transcript": self.generate_missing_transcript

        }

        if scenario not in scenarios:

            raise ValueError(
                f"Unknown scenario: {scenario}"
            )

        return scenarios[scenario]()

        # -------------------------------------------------
    # Empty Meeting
    # -------------------------------------------------

    def generate_empty_meeting(self) -> Meeting:

        return Meeting(

            meeting_id="MEETING_001",

            metadata={

                "candidate_name": "Alice",

                "candidate_email": "alice@example.com",

                "interviewer_names": ["Bob"]

            },

            participants=[],

            participant_events=[],

            audio_events=[],

            transcript=[]

        )

        # -------------------------------------------------
    # Normal Meeting
    # -------------------------------------------------

    def generate_normal_meeting(self) -> Meeting:

        meeting = self.generate_empty_meeting()

        alice_id = self.registry.register_participant("Alice")

        bob_id = self.registry.register_participant("Bob")

        alice = self.registry.get_participant(alice_id)

        bob = self.registry.get_participant(bob_id)

        meeting.participants.extend([

            alice,

            bob

        ])

        meeting.participant_events = [

            {

                "participant_id": alice_id,

                "event": "join",

                "timestamp": datetime(
                    2026,7,10,10,0,1
                )

            },

            {

                "participant_id": bob_id,

                "event": "join",

                "timestamp": datetime(
                    2026,7,10,10,0,3
                )

            },

            {

                "participant_id": alice_id,

                "event": "screen_share_start",

                "timestamp": datetime(
                    2026,7,10,10,4,10
                )

            }

        ]

        meeting.audio_events = [

            {

                "participant_id": alice_id,

                "duration":420,

                "speaking_ratio":0.72,

                "timestamp":datetime(
                    2026,7,10,10,2,18
                )

            },

            {

                "participant_id":bob_id,

                "duration":160,

                "speaking_ratio":0.28,

                "timestamp":datetime(
                    2026,7,10,10,2,25
                )

            }

        ]

        meeting.transcript = [

            {

                "participant_id":bob_id,

                "text":"Welcome Alice.",

                "timestamp":datetime(
                    2026,7,10,10,0,35
                )

            },

            {

                "participant_id":alice_id,

                "text":"Hi, I'm Alice.",

                "timestamp":datetime(
                    2026,7,10,10,0,42
                )

            },

            {

                "participant_id":alice_id,

                "text":"Let me share my project.",

                "timestamp":datetime(
                    2026,7,10,10,4,12
                )

            }

        ]

        return meeting
        # -------------------------------------------------
    # Wrong Metadata
    # -------------------------------------------------

    def generate_wrong_metadata(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        meeting.metadata["candidate_name"] = "Charlie"

        meeting.metadata["candidate_email"] = "charlie@example.com"

        return meeting


    # -------------------------------------------------
    # Missing Metadata
    # -------------------------------------------------

    def generate_missing_metadata(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        meeting.metadata = {}

        return meeting


    # -------------------------------------------------
    # Candidate Renamed
    # -------------------------------------------------

    def generate_candidate_renamed(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        participant = meeting.participants[0]

        participant.aliases.append(participant.display_name)

        participant.display_name = "MacBook Pro"

        participant.version += 1

        return meeting


    # -------------------------------------------------
    # Silent Observer
    # -------------------------------------------------

    def generate_silent_observer(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        meeting.audio_events = []

        meeting.transcript = []

        meeting.participant_events = []

        return meeting


    # -------------------------------------------------
    # Conflicting Evidence
    # -------------------------------------------------

    def generate_conflicting_evidence(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        return meeting


    # -------------------------------------------------
    # Ambiguous Candidates
    # -------------------------------------------------

    def generate_ambiguous_candidates(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        return meeting


    # -------------------------------------------------
    # Screen Share Only
    # -------------------------------------------------

    def generate_screen_share_only(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        meeting.audio_events = []

        meeting.transcript = []

        return meeting


    # -------------------------------------------------
    # Missing Transcript
    # -------------------------------------------------

    def generate_missing_transcript(self) -> Meeting:

        meeting = self.generate_normal_meeting()

        meeting.transcript = []

        return meeting    








    