"""
Central configuration for all evidence signals.

All extractors obtain their confidence,
likelihood ratios and reliability values
from this file.
"""

SIGNAL_CONFIG = {

    "candidate_name_match": {

        "confidence": 0.95,

        "likelihood_ratio": 2.5,

        "reliability": 1.00,

        "description": "Display name matches metadata candidate."

    },

    "high_speaking_ratio": {

        "confidence": 0.90,

        "likelihood_ratio": 2.0,

        "reliability": 0.90,

        "description": "Participant dominated conversation."

    },

    "self_introduction": {

        "confidence": 0.98,

        "likelihood_ratio": 3.5,

        "reliability": 0.85,

        "description": "Participant introduced themselves."

    },

    "screen_share": {

        "confidence": 0.95,

        "likelihood_ratio": 4.0,

        "reliability": 0.98,

        "description": "Participant shared screen."

    }

}