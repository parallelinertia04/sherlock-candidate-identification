import math

from models.evidence import Evidence
from models.participant_state import ParticipantState


class BayesianEngine:
    """
    Bayesian log-odds fusion engine.

    Updates the probability of each participant being the candidate
    whenever a new piece of evidence arrives.
    """

    def update(
      self,
      state: ParticipantState,
      evidence: Evidence
      ) -> ParticipantState:

      weighted_lr = (

        evidence.likelihood_ratio

        * evidence.confidence

        * evidence.reliability)

      weighted_lr = max(weighted_lr, 1e-6)
      previous_probability = state.probability

      # Store contribution for later learning
      evidence.weighted_contribution = weighted_lr

      state.log_odds += math.log(weighted_lr)

      state.probability = (

          math.exp(state.log_odds)

          /

          (1 + math.exp(state.log_odds)))

      state.evidence_history.append(evidence)

      

      state.confidence_history.add(

        signal=evidence.signal,

        before=previous_probability,

        after=state.probability,

        explanation=evidence.explanation)

      return state