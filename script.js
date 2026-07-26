async function checkCreditScore() {

    const button = document.querySelector("button");

    button.innerText = "Checking...";
    button.disabled = true;

    const data = {
        Age: document.getElementById("age").value,
        Income: document.getElementById("income").value,
        LoanAmount: document.getElementById("loan").value,
        CreditHistory: document.getElementById("history").value,
        EmploymentYears: document.getElementById("employment").value
    };

    try {

        const response = await fetch("/predict", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (result.success) {

            const score = result.score;

            document.getElementById("score").innerText = score;
            document.getElementById("risk").innerText = result.risk;
            document.getElementById("message").innerText = result.message;

            // Meter needle movement
            let angle = ((score - 300) / 550) * 180;

            angle = Math.max(0, Math.min(180, angle));

            document.getElementById("needle").style.transform =
                `rotate(${angle}deg)`;

            updateRiskColor(score);

        } else {

            alert("Error: " + result.error);

        }

    } catch (error) {

        alert("Server Error: " + error);

    }

    button.innerText = "▣ Check Credit Score";
    button.disabled = false;
}


function updateRiskColor(score) {

    const riskBox = document.getElementById("riskBox");
    const riskText = document.getElementById("risk");
    const scoreText = document.getElementById("score");

    if (score < 550) {

        riskBox.style.background = "#fee2e2";
        riskBox.style.borderColor = "#fecaca";

        riskText.style.color = "#dc2626";
        scoreText.style.color = "#dc2626";

    } else if (score < 650) {

        riskBox.style.background = "#ffedd5";
        riskBox.style.borderColor = "#fed7aa";

        riskText.style.color = "#ea580c";
        scoreText.style.color = "#ea580c";

    } else {

        riskBox.style.background = "#ecfdf5";
        riskBox.style.borderColor = "#bbf7d0";

        riskText.style.color = "#16a34a";
        scoreText.style.color = "#16a34a";

    }
}