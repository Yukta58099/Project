
const API_URL = "http://127.0.0.1:8000";

// Show purchase form
function showForm() {
    document.getElementById("purchaseForm").style.display = "block";
}

// Hide purchase form
function hideForm() {
    document.getElementById("purchaseForm").style.display = "none";
}

// GET API - Fetch purchase records
async function loadPurchases() {

    const response = await fetch(`http://127.0.0.1:8000/purchase`);

    const data = await response.json();

    const table = document.getElementById("purchaseList");

    table.innerHTML = "";

    if (data.length === 0) {
        table.innerHTML = `
            <tr>
                <td colspan="5">No purchase records found</td>
            </tr>
        `;
        return;
    }

    data.forEach(item => {

        table.innerHTML += `
            <tr>
                <td>${item.p_id}</td>
                <td>${item.p_name}</td>
                <td>${item.p_type}</td>
                <td>₹${item.p_amount}</td>
                <td>${item.p_status}</td>
            </tr>
        `;

    });
}


// POST API - Add new purchase
document.getElementById("addForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const purchase = {
        p_id: Number(document.getElementById("p_id").value),
        p_name: document.getElementById("p_name").value,
        p_type: document.getElementById("p_type").value,
        p_amount: Number(document.getElementById("p_amount").value),
        p_status: document.getElementById("p_status").value
    };

    const response = await fetch(`http://127.0.0.1:8000/addpurchase`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(purchase)

    });

    const result = await response.json();

    if (response.ok) {

        document.getElementById("message").innerText = result.message;

        document.getElementById("addForm").reset();

        hideForm();

        loadPurchases();

    } else {

        document.getElementById("message").innerText =
            result.detail || "Unable to add purchase";

    }

});


// Load records when page opens
loadPurchases();
