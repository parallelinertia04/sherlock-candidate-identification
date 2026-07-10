#main.py
from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService


def main():

    # ------------------------------------
    # Generate Synthetic Meeting
    # ------------------------------------

    generator = MeetingGenerator()

    meeting = generator.generate_two_participant_meeting()

    # ------------------------------------
    # Run Sherlock
    # ------------------------------------

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    # ------------------------------------
    # Final Decision
    # ------------------------------------

    print("\n========== FINAL DECISION ==========\n")

    print("Participant :", decision.participant_id)

    print("Confidence :", round(decision.confidence, 3))

    print("State :", decision.state)

    # ------------------------------------
    # Evidence Used
    # ------------------------------------

    print("\n========== EVIDENCE ==========\n")

    for explanation in decision.explanation:

        print("-", explanation)

    # ------------------------------------
    # Confidence Evolution
    # ------------------------------------

    print("\n========== CONFIDENCE EVOLUTION ==========\n")

    for step in decision.confidence_history:

        print(

            f"{step.signal:<30}"

            f"{step.probability_before:.3f}"

            f"  ->  "

            f"{step.probability_after:.3f}"

        )

    # ------------------------------------
    # Human Review
    # ------------------------------------

    print("\n========== LEARNING ==========\n")

    print("Review Passed :", result["review_passed"])

    print()

    print("Current Source Weights")

    print(result["weights"])

    # ------------------------------------
    # Conflict Detection
    # ------------------------------------

    conflict = result["conflict"]

    print("\n========== CONFLICT ==========\n")

    print("Conflict :", conflict.has_conflict)

    print("Severity :", conflict.severity)

    print("Sources :", conflict.conflicting_sources)

    print("Reason :", conflict.explanation)


if __name__ == "__main__":
    main()