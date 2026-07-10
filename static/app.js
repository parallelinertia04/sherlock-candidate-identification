async function runSherlock() {

    const scenario = document.getElementById("scenario").value;

    const response = await fetch("/run", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            scenario: scenario
        })

    });

    const data = await response.json();

    //------------------------------------
// Summary Cards
//------------------------------------

    document.getElementById("summaryCandidate").innerHTML =
        data.participant;

    document.getElementById("summaryConfidence").innerHTML =
        Math.round(data.confidence * 100) + "%";

    document.getElementById("summaryEvidence").innerHTML =
        data.evidence.length;

    document.getElementById("summaryConflict").innerHTML =
        data.conflict.has_conflict ? "Yes" : "None";

    //-------------------------------------
    // Decision Panel
    //-------------------------------------

    let badgeClass = "likely";

    if (data.state.toLowerCase() === "confirmed")
        badgeClass = "confirmed";

    else if (data.state.toLowerCase() === "uncertain")
        badgeClass = "uncertain";

    else if (data.state.toLowerCase() === "rejected")
        badgeClass = "rejected";

    document.getElementById("decisionContent").innerHTML = `

        <div class="card">

            <p><strong>Participant</strong></p>

            <h2>${data.participant}</h2>

            <br>

            <span class="badge ${badgeClass}">
                ${data.state}
            </span>

        </div>

    `;

    //-------------------------------------
// Confidence Gauge
//-------------------------------------

const percentage = Math.round(data.confidence * 100);

const radius = 90;

const circumference = 2 * Math.PI * radius;

const finalOffset =
    circumference - (percentage / 100) * circumference;


//-------------------------------------
// Dynamic Color
//-------------------------------------

let gaugeColor;

if (percentage >= 90) {

    gaugeColor = "#22c55e";      // Green

}
else if (percentage >= 70) {

    gaugeColor = "#eab308";      // Yellow

}
else if (percentage >= 50) {

    gaugeColor = "#f97316";      // Orange

}
else {

    gaugeColor = "#ef4444";      // Red

}


//-------------------------------------
// Draw Gauge
//-------------------------------------

document.getElementById("confidenceContent").innerHTML = `

<div class="gauge-container">

    <div class="gauge">

        <svg width="220" height="220">

            <circle

                class="gauge-bg"

                cx="110"

                cy="110"

                r="${radius}"

            ></circle>

            <circle

                id="animatedGauge"

                class="gauge-progress"

                cx="110"

                cy="110"

                r="${radius}"

                stroke="${gaugeColor}"

                stroke-dasharray="${circumference}"

                stroke-dashoffset="${circumference}"

            ></circle>

        </svg>

        <div class="gauge-text">

            <h1 id="gaugePercent">0%</h1>

            <p>Bayesian Confidence</p>

        </div>

    </div>

</div>

`;


//-------------------------------------
// Animate Gauge
//-------------------------------------

const gauge = document.getElementById("animatedGauge");

const gaugeText = document.getElementById("gaugePercent");

let current = 0;

const duration = 1200;

const frames = 60;

const step = percentage / frames;

const interval = duration / frames;

const animation = setInterval(() => {

    current += step;

    if (current >= percentage) {

        current = percentage;

        clearInterval(animation);

    }

    gaugeText.innerHTML = Math.round(current) + "%";

    const offset =
        circumference - (current / 100) * circumference;

    gauge.style.strokeDashoffset = offset;

}, interval);

    

   



    //-------------------------------------
    // Evidence
    //-------------------------------------

    let evidenceHTML = `<div class="evidence-grid">`;

    const icons = {

        "Display name matches metadata candidate.":"📄",

        "Participant dominated conversation.":"🎤",

        "Participant introduced themselves.":"💬",

        "Participant shared screen.":"🖥️"

    };

    data.evidence.forEach(item=>{

        let icon = icons[item] || "🔍";

        evidenceHTML += `

        <div class="evidence-card">

            <h3>${icon}</h3>

            <p>${item}</p>

        </div>

        `;

    });

    evidenceHTML += "</div>";

    document.getElementById("evidenceContent").innerHTML = evidenceHTML;

    //-------------------------------------
    // Confidence Evolution
    //-------------------------------------

    let timeline = "";

    data.confidence_history.forEach(step=>{

        timeline += `

        <div class="timeline-item">

            <strong>${step.signal}</strong>

            <br><br>

            ${step.before}

            →

            ${step.after}

        </div>

        `;

    });

    document.getElementById("timelineContent").innerHTML = timeline;

    //-------------------------------------
    // Conflict
    //-------------------------------------

    const conflictColor =

        data.conflict.has_conflict ?

        "#dc2626"

        :

        "#16a34a";

    document.getElementById("conflictContent").innerHTML = `

        <div class="card">

            <h2 style="color:${conflictColor}">

                ${data.conflict.has_conflict ? "Conflict Detected" : "No Conflict"}

            </h2>

            <br>

            <p><strong>Severity</strong>

            ${data.conflict.severity}</p>

            <br>

            <p>${data.conflict.reason}</p>

        </div>

    `;

    //-------------------------------------
    // Learning
    //-------------------------------------

    let learningHTML = `

        <div class="card">

        <p>

        <strong>Human Review</strong>

        </p>

        <br>

        ${data.review_passed ? "✅ Passed" : "❌ Failed"}

        <br><br>

        <hr>

        <br>

        <strong>Source Weights</strong>

        <br><br>

    `;

    for(const source in data.weights){

        let weight = data.weights[source];

        let percent = Math.round(weight*100);

        learningHTML += `

            <p>

            ${source.toUpperCase()}

            </p>

            <div class="progress">

                <div class="progress-fill"

                     style="width:${percent}%">

                </div>

            </div>

            <br>

        `;

    }

    learningHTML += "</div>";

    document.getElementById("learningContent").innerHTML = learningHTML;

}