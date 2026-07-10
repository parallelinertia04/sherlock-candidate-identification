from tests.test_utils import run_pipeline


def test_normal_meeting():

    result = run_pipeline()

    decision = result["decision"]

    assert decision.participant_id == "P0001"

    assert decision.confidence > 0.90

    assert decision.state == "Confirmed"

    assert len(decision.explanation) > 0

    print("\nPASS : Normal Meeting")