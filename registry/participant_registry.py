from models.participant import Participant
from typing import Dict


class ParticipantRegistry:

    def __init__(self):

        self.participants: Dict[str, Participant] = {}
        self._next_id = 1

    def register_participant(self, display_name: str) -> str:
      """
      Register a new participant and return the stable ID.
      """

      stable_id = f"P{self._next_id:04d}"
      self._next_id += 1

      participant = Participant(
        stable_id=stable_id,
        display_name=display_name
      )

      self.participants[stable_id] = participant

      return stable_id
    
    def get_participant(self, stable_id: str) -> Participant | None:
        """
        Returns a participant using the stable ID.
        """

        return self.participants.get(stable_id)
    def get_active_participants(self) -> list[Participant]:
      """
      Returns all participants that are currently active.
      """

      return [
        participant
        for participant in self.participants.values()
        if participant.active
      ]
    
    def rename_participant(self, stable_id: str, new_name: str) -> bool:
      """
      Update a participant's display name while preserving
      the stable ID.

      Returns True if successful.
      Returns False if participant does not exist.
      """

      participant = self.get_participant(stable_id)

      if participant is None:
        return False

    # Save previous name
      if participant.display_name not in participant.aliases:
        participant.aliases.append(participant.display_name)

      # Update current name
      participant.display_name = new_name

      # Increment version
      participant.version += 1

      return True
    
    def participant_left(self, stable_id: str) -> bool:
      """
      Marks a participant as inactive.
      """

      participant = self.get_participant(stable_id)

      if participant is None:
        return False

      participant.active = False

      return True
    
    def participant_rejoined(self, stable_id: str) -> bool:
      """
      Marks a participant as active again.
      """

      participant = self.get_participant(stable_id)

      if participant is None:
        return False

      participant.active = True

      return True
        