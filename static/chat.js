document.addEventListener("DOMContentLoaded", function() {
    const chat = document.getElementById("chat");
    const form = document.getElementById("chatForm");
    const queryInput = document.getElementById("query");

    form.addEventListener("submit", async function(e) {
        e.preventDefault();
        const userQuery = queryInput.value.trim();
        if (!userQuery) return;
        chat.innerHTML += `<div class='user'>You: ${userQuery}</div>`;
        queryInput.value = "";
        chat.innerHTML += `<div class='bot'>Thinking...</div>`;
        const res = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query: userQuery })
        });
        const data = await res.json();
        chat.querySelector(".bot:last-child").remove();
        if (data.recommendations && data.recommendations.length) {
            data.recommendations.forEach(rec => {
                chat.innerHTML += `<div class='recommendation'><b>${rec.name}</b> (${rec.area})<br>${rec.one_liner}<br><i>Signature:</i> ${rec.signature_dish}<br><i>Est. Price:</i> ₹${rec.est_price_inr}</div>`;
            });
        } else {
            chat.innerHTML += `<div class='bot'>No recommendations found.</div>`;
        }
        chat.scrollTop = chat.scrollHeight;
    });
});
