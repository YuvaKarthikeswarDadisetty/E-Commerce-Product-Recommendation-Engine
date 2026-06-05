async function getRecommendations() {
    const userId = document.getElementById("userId").value;
    const list = document.getElementById("results");

    list.innerHTML = "<p class='loading'>Loading recommendations...</p>";

    try {
        const res = await fetch(`/recommend/${userId}`);
        const data = await res.json();

        list.innerHTML = "";

        data.recommendations.forEach(item => {
            const li = document.createElement("li");
            li.innerHTML = `
                <strong>${item.name}</strong><br>
                Category: ${item.category}<br>
                Score: ${item.score}
            `;
            list.appendChild(li);
        });

    } catch (error) {
        list.innerHTML = "<p style='color:red;'>Error fetching recommendations</p>";
    }
}