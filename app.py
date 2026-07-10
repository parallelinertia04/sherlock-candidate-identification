from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

from synthetic.meeting_generator import MeetingGenerator
from services.sherlock_service import SherlockService

app = Flask(__name__)


# ---------------------------------------------------
# Home Page
# ---------------------------------------------------

@app.route("/")

def home():

    return render_template("index.html")


# ---------------------------------------------------
# Run Sherlock
# ---------------------------------------------------

@app.route("/run", methods=["POST"])

def run_pipeline():

    data = request.get_json()

    scenario = data.get(

        "scenario",

        "normal"

    )

    generator = MeetingGenerator()

    meeting = generator.generate(scenario)

    service = SherlockService()

    result = service.process_meeting(

        meeting,

        actual_candidate_id="P0001"

    )

    decision = result["decision"]

    conflict = result["conflict"]

    response = {

        "participant": decision.participant_id,

        "confidence": round(

            decision.confidence,

            3

        ),

        "state": decision.state,

        "evidence": decision.explanation,

        "confidence_history": [

            {

                "signal": step.signal,

                "before": round(

                    step.probability_before,

                    3

                ),

                "after": round(

                    step.probability_after,

                    3

                )

            }

            for step in decision.confidence_history

        ],

        "review_passed":

            result["review_passed"],

        "weights":

            result["weights"],

        "conflict": {

            "has_conflict":

                conflict.has_conflict,

            "severity":

                conflict.severity,

            "sources":

                conflict.conflicting_sources,

            "reason":

                conflict.explanation

        }

    }

    return jsonify(response)


# ---------------------------------------------------

if __name__ == "__main__":

    app.run(

        debug=True

    )