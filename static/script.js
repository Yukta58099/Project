const API_URL = "http://127.0.0.1:8000";

const purchaseForm = document.getElementById("purchaseForm");
const addForm = document.getElementById("addForm");
const purchaseList = document.getElementById("purchaseList");
const message = document.getElementById("message");
const totalAmount = document.getElementById("totalAmount");


// Show purchase form
function showForm() {
    purchaseForm.style.display = "block";
    document.getElementById("p_id").focus();
}


// Hide purchase form
function hideForm() {
    purchaseForm.style.display = "none";
    addForm.reset();
}


// Display success or error messages
function showMessage(text, type = "success") {
    message.textContent = text;
    message.className = type;

    setTimeout(() => {
        message.textContent = "";
        message.className = "";
    }, 3000);
}


// Format amount as Indian currency
function formatAmount(amount) {
    return Number(amount || 0).toLocaleString("en-IN", {
        style: "currency",
        currency: "INR"
    });
}


// GET /purchase - Fetch purchase records
async function loadPurchases() {
    purchaseList.innerHTML = `
        <tr>
            <td colspan="6" class="loading-message">
                Loading purchases...
            </td>
        </tr>
    `;

    try {
        const response = await fetch(`${API_URL}/purchase`);

        if (!response.ok) {
            throw new Error("Unable to fetch purchase records");
        }

        const data = await response.json();

        purchaseList.innerHTML = "";

        if (data.length === 0) {
            purchaseList.innerHTML = `
                <tr>
                    <td colspan="6">
                        No purchase records found
                    </td>
                </tr>
            `;

            await loadTotal();
            return;
        }

        data.forEach((item) => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${item.p_id}</td>
                <td>${escapeHtml(item.p_name)}</td>
                <td>${escapeHtml(item.p_type)}</td>
                <td>${formatAmount(item.p_amount)}</td>
                <td>
                    <span class="status ${getStatusClass(item.p_status)}">
                        ${escapeHtml(item.p_status)}
                    </span>
                </td>
                <td class="action-buttons">
                    <button
                        type="button"
                        class="update-button"
                        onclick="updatePurchase(
                            ${item.p_id},
                            '${escapeForJavaScript(item.p_status)}'
                        )"
                    >
                        Update
                    </button>

                    <button
                        type="button"
                        class="delete-button"
                        onclick="deletePurchase(${item.p_id})"
                    >
                        Delete
                    </button>
                </td>
            `;

            purchaseList.appendChild(row);
        });

        await loadTotal();

    } catch (error) {
        purchaseList.innerHTML = `
            <tr>
                <td colspan="6">
                    Unable to load purchase records
                </td>
            </tr>
        `;

        showMessage(error.message, "error");
    }
}


// POST /addpurchase - Add a purchase
addForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const purchase = {
        p_id: Number(document.getElementById("p_id").value),
        p_name: document.getElementById("p_name").value.trim(),
        p_type: document.getElementById("p_type").value.trim(),
        p_amount: Number(document.getElementById("p_amount").value),
        p_status: document.getElementById("p_status").value
    };

    if (
        purchase.p_id <= 0 ||
        purchase.p_name === "" ||
        purchase.p_type === "" ||
        purchase.p_amount < 0
    ) {
        showMessage("Please enter valid purchase details.", "error");
        return;
    }

    try {
        const response = await fetch(`${API_URL}/addpurchase`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(purchase)
        });

        const result = await getResponseData(response);

        if (!response.ok) {
            throw new Error(getErrorMessage(result, "Unable to add purchase"));
        }

        showMessage(
            result.message || "New purchase added successfully"
        );

        hideForm();
        await loadPurchases();

    } catch (error) {
        showMessage(error.message, "error");
    }
});


// PUT /Updatepurchase - Update purchase status
async function updatePurchase(purchaseId, currentStatus) {
    const suggestedStatus =
        currentStatus === "Pending" ? "Purchased" : "Pending";

    const newStatus = window.prompt(
        "Enter the new status: Pending or Purchased",
        suggestedStatus
    );

    if (newStatus === null) {
        return;
    }

    const formattedStatus = newStatus.trim().toLowerCase();

    if (
        formattedStatus !== "pending" &&
        formattedStatus !== "purchased"
    ) {
        showMessage(
            "Status must be either Pending or Purchased.",
            "error"
        );
        return;
    }

    const status =
        formattedStatus === "pending" ? "Pending" : "Purchased";

    try {
        const response = await fetch(`${API_URL}/Updatepurchase`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                p_id: purchaseId,
                p_status: status
            })
        });

        const result = await getResponseData(response);

        if (!response.ok) {
            throw new Error(
                getErrorMessage(result, "Unable to update purchase")
            );
        }

        showMessage(result.message || "Updated successfully");

        await loadPurchases();

    } catch (error) {
        showMessage(error.message, "error");
    }
}


// DELETE /Deletepurchase - Delete a purchase
async function deletePurchase(purchaseId) {
    const confirmed = window.confirm(
        `Are you sure you want to delete purchase ID ${purchaseId}?`
    );

    if (!confirmed) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/Deletepurchase`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                p_id: purchaseId
            })
        });

        const result = await getResponseData(response);

        if (!response.ok) {
            throw new Error(
                getErrorMessage(result, "Unable to delete purchase")
            );
        }

        showMessage(result.message || "Deleted successfully");

        await loadPurchases();

    } catch (error) {
        showMessage(error.message, "error");
    }
}


// GET /Total - Fetch total purchase amount
async function loadTotal() {
    try {
        const response = await fetch(`${API_URL}/Total`);

        if (!response.ok) {
            throw new Error("Unable to calculate total");
        }

        const result = await response.json();

        /*
        Supports both possible API formats:

        Current API:
        [[5000]]

        Recommended API:
        {"total": 5000}
        */

        let total = 0;

        if (Array.isArray(result)) {
            total = result[0]?.[0] ?? 0;
        } else {
            total = result.total ?? 0;
        }

        totalAmount.textContent = formatAmount(total);

    } catch (error) {
        totalAmount.textContent = formatAmount(0);
        showMessage(error.message, "error");
    }
}


// Safely parse API responses
async function getResponseData(response) {
    try {
        return await response.json();
    } catch {
        return {};
    }
}


// Get FastAPI error message
function getErrorMessage(result, defaultMessage) {
    if (typeof result.detail === "string") {
        return result.detail;
    }

    if (Array.isArray(result.detail)) {
        return result.detail
            .map((error) => error.msg)
            .join(", ");
    }

    return result.message || defaultMessage;
}


// Protect table content from HTML injection
function escapeHtml(value) {
    return String(value ?? "")
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}


// Protect status value used in onclick
function escapeForJavaScript(value) {
    return String(value ?? "")
        .replaceAll("\\", "\\\\")
        .replaceAll("'", "\\'");
}


// Return CSS class based on status
function getStatusClass(status) {
    return String(status).toLowerCase() === "purchased"
        ? "purchased"
        : "pending";
}


// Load records when the page opens
document.addEventListener("DOMContentLoaded", function () {
    loadPurchases();
});
