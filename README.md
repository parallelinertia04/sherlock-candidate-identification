# 🕵️ Sherlock: Research-Backed Candidate Identification Engine

> **An explainable Bayesian candidate identification system for virtual interviews.**

Sherlock is a research-backed, modular candidate identification pipeline designed to determine **which participant in an online interview is the actual candidate**, even when meeting metadata is incomplete, incorrect, or conflicting.

Unlike rule-based approaches that rely on a single signal, Sherlock continuously combines **multiple weak evidence sources** using Bayesian inference, updates confidence in real time, explains every decision, and improves over time through selective online calibration.

---

## Dashboard

> *(Replace these placeholders with screenshots after uploading them to the `docs/` folder.)*

### Main Dashboard

![Dashboard](docs/dashboard.png)

### Bayesian Confidence Dashboard

![Confidence](docs/confidence.png)

---

# Why Sherlock?

The Sherlock Challenge emphasizes building systems that are robust, explainable, uncertainty-aware, and capable of learning from experience.

Sherlock was designed specifically around these engineering goals.

| Challenge Requirement | Sherlock Solution |
|----------------------|-------------------|
| ✅ Use multiple weak signals instead of relying on one rule | Bayesian fusion combines metadata, transcript, participant events, audio behaviour, and screen sharing. |
| ✅ Produce a confidence score | Continuous Bayesian confidence updates after every evidence signal. |
| ✅ Explain why a participant was selected | Evidence timeline, confidence evolution, audit logs, and supporting explanations are generated for every decision. |
| ✅ Continue learning | Human review and selective online calibration update only the evidence sources responsible for incorrect decisions. |
| ✅ Work in real time | Evidence is processed incrementally as meeting events arrive instead of waiting until the interview ends. |
| ✅ Gracefully handle uncertainty | Confidence states, conflict detection, and human review prevent overconfident incorrect predictions. |

---

# Overview

Modern virtual interview platforms contain multiple sources of information about participants.

Examples include:

- Meeting metadata
- Display names
- Participant events
- Speaking behaviour
- Screen sharing
- Conversation transcripts

Individually, these signals are often unreliable.

Examples include:

- Incorrect candidate names in calendar invites.
- Participants changing display names during interviews.
- Missing transcripts.
- Silent observers.
- Multiple participants with similar behaviour.
- Incomplete meeting metadata.

Rather than relying on a single heuristic, Sherlock continuously combines these weak evidence sources using Bayesian inference to estimate the probability that each participant is the interview candidate.

The result is a system that is:

- Explainable
- Confidence-aware
- Robust to noisy evidence
- Continuously improving through human feedback

---

# System Architecture

Sherlock follows a modular evidence-fusion architecture inspired by probabilistic reasoning, explainable AI, and online learning systems.

![Sherlock Candidate Identification Architecture](architecture_v4_with_implementation_final.png)

---

# End-to-End Workflow

Sherlock continuously processes evidence throughout an interview instead of making a single prediction after the meeting ends.

### 1. Evidence Extraction

Evidence is collected independently from multiple sources:

- Meeting metadata
- Participant events
- Audio behaviour
- Conversation transcript

Each extractor produces standardized evidence objects with associated confidence scores.

↓

### 2. Confidence Calibration

Raw evidence confidence is calibrated using source reliability weights.

This allows highly reliable sources (e.g., verified metadata) to contribute more than noisy sources (e.g., imperfect speech transcripts).

↓

### 3. Bayesian Evidence Fusion

Each evidence signal updates the candidate probability using Bayesian inference.

Instead of replacing previous estimates, every new signal incrementally updates the participant's confidence.

↓

### 4. Conflict Detection

Conflicting evidence between participants is detected before producing a final prediction.

Rather than forcing an incorrect decision, Sherlock identifies uncertainty and requests human review when required.

↓

### 5. Explainability

Every Bayesian update is recorded.

Sherlock generates:

- Supporting evidence
- Confidence evolution
- Evidence timeline
- Audit logs
- Final explanation

allowing reviewers to understand exactly why a participant was selected.

↓

### 6. Human Review

Ground-truth candidate labels validate the final prediction.

Correct decisions reinforce confidence in reliable sources.

Incorrect decisions trigger selective recalibration.

↓

### 7. Continuous Learning

Only evidence sources that contributed significantly to incorrect decisions are updated.

Reliable sources remain unchanged, preventing unnecessary degradation and enabling stable long-term learning.

---
# Key Engineering Contributions

Sherlock extends a standard candidate identification pipeline with several engineering components inspired by research in Bayesian inference, explainable AI (XAI), and online learning systems.

These additions improve robustness, transparency, and production readiness while remaining modular and easy to extend.

---

### Stable Identity Resolution

Virtual meeting platforms allow participants to change their display names at any point during a meeting.

To avoid identity fragmentation, Sherlock maintains an immutable participant registry using stable participant IDs. Display names are treated as mutable attributes, ensuring identity remains consistent even when participants rename themselves.

**Benefits**

- Robust to display name changes
- Prevents duplicate participant identities
- Mirrors how modern meeting SDKs manage participants

---

### Multi-Source Evidence Fusion

Rather than relying on a single rule, Sherlock continuously combines weak evidence from multiple independent sources.

Current evidence sources include:

- Meeting metadata
- Participant events
- Conversation transcript
- Audio behaviour
- Screen sharing activity

Each source contributes probabilistically to the candidate confidence through Bayesian inference.

This enables Sherlock to remain reliable even when one or more sources are incomplete or incorrect.

---

### Continuous Bayesian Confidence Updates

Instead of waiting until the meeting ends, Sherlock updates candidate confidence whenever new evidence becomes available.

Every evidence signal contributes to an evolving probability estimate, allowing confidence to increase (or decrease) as the interview progresses.

This incremental reasoning makes Sherlock suitable for real-time inference rather than offline post-processing.

### Bayesian Confidence Visualization

The confidence dashboard visualizes how Sherlock incrementally updates candidate probability using Bayesian inference, providing an intuitive view of the system's confidence throughout the identification process.

![Bayesian Confidence](screenshots/confidence.png)


---

### Explainable Decision Making

Every prediction generated by Sherlock is accompanied by a complete explanation.

The explainability layer records:

- Supporting evidence
- Confidence evolution
- Evidence timeline
- Bayesian update history
- Audit logs
- Final decision rationale

Rather than acting as a black-box classifier, Sherlock allows reviewers to inspect how each evidence source influenced the final prediction.

### Explainable Evidence Visualization

Sherlock explains every prediction through evidence cards that summarize the strongest supporting signals, enabling reviewers to understand why a participant was selected rather than only viewing the final decision.

![Evidence Cards](screenshots/evidence.png)

---

### Conflict Detection & Uncertainty Management

Real-world meetings often contain conflicting evidence.

Examples include:

- Incorrect meeting metadata
- Multiple active participants
- Similar speaking behaviour
- Missing transcript segments

Instead of forcing a prediction, Sherlock detects conflicting evidence, quantifies uncertainty, and triggers human review when confidence is insufficient.

This prevents overconfident incorrect decisions and improves system reliability.

---

### Human-in-the-Loop Learning

Every final prediction can be validated against the ground-truth candidate.

Human feedback becomes a learning signal that enables Sherlock to improve over time.

Rather than replacing the Bayesian model, human review acts as a supervision layer that continuously refines source reliability.

---

### Selective Online Calibration

A naïve calibration strategy would reduce the weight of every evidence source whenever an incorrect prediction occurs.

Sherlock instead performs **selective online calibration**.

Only evidence sources that significantly contributed to an incorrect decision are updated.

Contribution-aware calibration provides several advantages:

- Prevents unnecessary weight degradation
- Preserves reliable evidence sources
- Improves long-term stability
- Produces more interpretable learning behaviour

This design more closely reflects production machine learning systems than simple global weight updates.

---

# Evaluation Strategy

Sherlock is evaluated using **scenario-driven synthetic meetings** that reproduce realistic interview conditions.

Rather than measuring performance on a single ideal dataset, the evaluation intentionally introduces noisy, incomplete, and conflicting evidence to validate system robustness.

Implemented evaluation scenarios include:

| Scenario | Purpose |
|----------|---------|
| Normal Meeting | Baseline candidate identification |
| Wrong Metadata | Metadata robustness |
| Missing Metadata | Missing signal handling |
| Candidate Renamed | Stable identity resolution |
| Silent Observer | Ignore passive participants |
| Missing Transcript | Transcript failure tolerance |
| Screen Share Only | Behaviour-only inference |
| Ambiguous Candidates | Multiple plausible candidates |
| Conflicting Evidence | Bayesian conflict handling |
| Confidence Evolution | Continuous probability updates |

These scenarios verify that Sherlock continues to produce explainable confidence estimates while gracefully handling uncertainty.

> A detailed evaluation methodology, testing workflow, and validation metrics are available in **EVALUATION.md**.

---

# Interactive Dashboard

Sherlock includes an interactive web dashboard that visualizes the complete inference pipeline.

The dashboard transforms probabilistic reasoning into an intuitive workflow suitable for demonstrations, debugging, and model inspection.

Current dashboard features include:

- Candidate summary cards
- Bayesian confidence gauge
- Final decision panel
- Evidence cards
- Confidence evolution
- Conflict detection panel
- Human review status
- Source reliability visualization

The dashboard demonstrates not only **who** Sherlock selected, but also **why** that participant was selected and **how** confidence evolved throughout the meeting.

---

## Dashboard Preview

![Dashboard](screenshots/dashboard.png)

The dashboard provides a real-time view of:

- Bayesian confidence updates
- Supporting evidence
- Confidence evolution
- Conflict detection
- Human feedback
- Online calibration

making Sherlock significantly easier to inspect and debug than traditional rule-based systems.

# Repository Structure

```
Sherlock/
│
├── app.py                     # Flask web application
├── main.py                    # Command-line pipeline entry point
├── requirements.txt
├── README.md
├── EVALUATION.md
│
├── calibration/               # Online calibration & learning
├── confidence/                # Confidence estimation
├── decision/                  # Final decision engine
├── explainability/            # Evidence timeline & audit logging
├── extraction/                # Metadata, audio, transcript and participant extractors
├── fusion/                    # Bayesian fusion & conflict detection
├── models/                    # Core data models
├── pipeline/                  # End-to-end orchestration
├── registry/                  # Stable participant identity registry
├── review/                    # Human review workflow
├── services/                  # Sherlock service layer
├── state_machine/             # Confidence state classification
├── synthetic/                 # Synthetic meeting generation
├── templates/                 # Flask HTML templates
├── static/                    # CSS & JavaScript dashboard
├── tests/                     # Automated test suite
│
└── docs/                      # Dashboard screenshots
```

The modular architecture keeps each component independent, making Sherlock easier to test, extend, and maintain.

---

# Technologies Used

### Programming Language

- Python 3.12

### Backend

- Flask

### Testing

- PyTest

### Core Concepts

- Bayesian Inference
- Multi-source Evidence Fusion
- Explainable AI (XAI)
- Online Learning
- Human-in-the-Loop Systems
- Confidence Calibration
- Probabilistic Decision Making

### Frontend

- HTML5
- CSS3
- JavaScript

### Development

- Git
- GitHub

---

# Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/sherlock.git

cd sherlock
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the Dashboard

```bash
python app.py
```

Open your browser and navigate to:

```
http://127.0.0.1:5000
```

or

```
http://localhost:5000
```

The interactive dashboard allows you to:

- Select a meeting scenario
- Run the Sherlock pipeline
- Inspect Bayesian confidence updates
- View supporting evidence
- Analyze confidence evolution
- Monitor conflict detection
- Observe online calibration behaviour

---

## 5. Run the Test Suite

Execute all automated tests:

```bash
pytest -v
```

Sherlock includes scenario-based tests covering:

- Normal meetings
- Incorrect metadata
- Missing metadata
- Participant renaming
- Silent observers
- Missing transcripts
- Screen-share-only meetings
- Ambiguous candidates
- Conflicting evidence
- Confidence evolution

---

# Future Extensions

The current implementation demonstrates a complete research-backed candidate identification pipeline. Future work will focus on extending Sherlock toward production-scale deployment.

Potential extensions include:

- Real-time meeting stream ingestion
- Graph-Based Participant Relationship Modelling: Transition the flat Identity Registry into a directed Graph Network (using Neo4j or NetworkX). By mapping interaction edges between candidates, specific interviewers, and HR coordinators across the organization, the system can flag structural relationship anomalies
- Adaptive Bayesian priors based on historical meetings: Instead of initializing every meeting with a static neutral prior distribution (0.5) , the system will run pre-meeting graph queries to adjust initial weights dynamically based on historical organizational patterns, past interviewer tendencies, and scheduled candidate profiles.


These enhancements build naturally on Sherlock's modular architecture without requiring fundamental changes to the existing pipeline.