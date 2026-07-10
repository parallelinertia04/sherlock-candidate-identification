# Sherlock Evaluation Methodology

## Objective

Evaluate whether Sherlock correctly identifies the interview candidate under realistic and challenging meeting conditions while remaining explainable and robust to noisy or incomplete evidence.

---

## Evaluation Strategy

Evaluation follows a scenario-driven methodology.

Rather than evaluating on a single dataset, Sherlock is tested against synthetic meetings representing common failure modes observed in virtual interview platforms.

Each scenario isolates one challenge while keeping other conditions controlled.

---

## ## Evaluation Scenarios

| Scenario | Purpose |
| :--- | :--- |
| **Normal Meeting** | Baseline correctness |
| **Wrong Metadata** | Metadata robustness |
| **Missing Metadata** | Missing signal handling |
| **Candidate Renamed** | Stable identity resolution |
| **Silent Observer** | Ignore passive participants |
| **Missing Transcript** | Transcript failure tolerance |
| **Screen Share Only** | Behavioural evidence |
| **Ambiguous Candidates** | Competing evidence |
| **Conflicting Evidence** | Bayesian conflict handling |
| **Confidence Evolution** | Incremental inference validation |

---

## Evaluation Metrics

Sherlock is evaluated using both functional and behavioural metrics.

### Functional

- Correct candidate identified
- Correct confidence state
- Stable participant identity
- Correct evidence extraction

### Behavioural

- Bayesian confidence updates correctly
- Evidence timeline generated
- Explainability preserved
- Human review flag generated when necessary
- Conflict detection accuracy
- Online calibration behaviour

---

## Human-in-the-loop Validation

After each inference:

1. Final prediction is reviewed.
2. Ground truth candidate is supplied.
3. Incorrect predictions trigger selective online calibration.
4. Only contributing evidence sources are updated.

This prevents reliable sources from being unnecessarily penalized.

---

## Robustness

The evaluation intentionally introduces:

- Missing metadata
- Incorrect metadata
- Missing transcript
- Renamed participants
- Silent observers
- Conflicting evidence
- Partial behavioural signals

to ensure Sherlock remains stable under realistic operating conditions.

---

## Explainability Validation

Every prediction is verified to include:

- Final decision
- Confidence score
- Confidence state
- Supporting evidence
- Bayesian confidence evolution
- Conflict explanation
- Human review outcome
- Updated source weights

---

## Test Execution

Run all automated tests:

```bash
pytest -v
```

---

## Current Result

All implemented evaluation scenarios pass successfully.

The evaluation demonstrates that Sherlock maintains correct candidate identification while remaining explainable, uncertainty-aware, and resilient to incomplete or conflicting evidence.