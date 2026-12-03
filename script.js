const bins = [
    {id: 101, area: "Main Street", level: 92},
    {id: 102, area: "School Road", level: 65},
    {id: 103, area: "Market Area", level: 85},
    {id: 104, area: "Bus Stand", level: 40},
    {id: 105, area: "Park Street", level: 30},
    {id: 106, area: "Village Center", level: 55}
];

let pickupCount = 0;

function displayBins() {

    const container = document.getElementById("binContainer");

    container.innerHTML = "";

    bins.forEach(bin => {

        let status = bin.level >= 80
            ? "⚠️ Collection Required"
            : "✅ Normal";

        container.innerHTML += `
            <div class="bin">

                <h3>Dustbin ${bin.id}</h3>

                <p>📍 ${bin.area}</p>

                <h3>${bin.level}% Full</h3>

                <div class="progress">
                    <div style="width:${bin.level}%"></div>
                </div>

                <p class="${bin.level >= 80 ? 'warning' : ''}">
                    ${status}
                </p>

            </div>
        `;

    });

    document.getElementById("totalBins").innerText = bins.length;

    let average = bins.reduce((sum, bin) =>
        sum + bin.level, 0) / bins.length;

    document.getElementById("capacity").innerText =
        Math.round(100 - average) + "%";

    document.getElementById("fullBins").innerText =
        bins.filter(bin => bin.level >= 80).length;
}

document.getElementById("pickupForm")
.addEventListener("submit", function(event) {

    event.preventDefault();

    const name = document.getElementById("username").value;
    const area = document.getElementById("area").value;
    const waste = document.getElementById("wasteType").value;

    pickupCount++;

    document.getElementById("requests").innerText = pickupCount;

    document.getElementById("message").innerText =
        `Thank you ${name}! Pickup request for ${waste} in ${area} submitted successfully.`;

    this.reset();

});

displayBins();