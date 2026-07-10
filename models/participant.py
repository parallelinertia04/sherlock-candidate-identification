from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Participant:
    """
    Represents one logical participant throughout the meeting.

    This object never changes its stable_id.
    Only display information and status change.
    """

    stable_id: str

    display_name: str

    aliases: List[str] = field(default_factory=list)

    active: bool = True

    join_time: Optional[datetime] = None

    leave_time: Optional[datetime] = None

    version: int = 1