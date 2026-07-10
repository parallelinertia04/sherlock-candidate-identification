from dataclasses import dataclass, field
from typing import List, Dict

from models.participant import Participant


@dataclass
class Meeting:
    """
    Represents one interview meeting.
    This is the input to the Sherlock pipeline.
    """

    meeting_id: str

    participants: List[Participant] = field(default_factory=list)

    metadata: Dict = field(default_factory=dict)

    transcript: List[Dict] = field(default_factory=list)

    audio_events: List[Dict] = field(default_factory=list)

    participant_events: List[Dict] = field(default_factory=list)