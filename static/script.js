
let selectedPrice = 0;

function selectFood(name, price) {
    document.getElementById("food").value = name;
    selectedPrice = price;

    document.getElementById("order").scrollIntoView({
        behavior: "smooth"
    });

    calculateTotal();
}

function calculateTotal() {
    const quantity = Number(document.getElementById("quantity").value);
    const total = selectedPrice * quantity;

    document.getElementById("total").textContent =
        "Total: ₹" + (total * 1).toFixed(2);
}

document.getElementById("quantity").addEventListener(
    "input",
    calculateTotal
);

document.getElementById("orderForm").addEventListener(
    "submit",
    async function(event) {
        event.preventDefault();

        const message = document.getElementById("message");

        const name = document.getElementById("name").value.trim();
        const phone = document.getElementById("phone").value.trim();
        const address = document.getElementById("address").value.trim();
        const food = document.getElementById("food").value;
        const quantity = Number(document.getElementById("quantity").value);

        if (!food || selectedPrice === 0) {
            message.textContent = "Please select a food item from the menu.";
            return;
        }

        if (!name || !phone || !address ||
            !Number.isInteger(quantity) || quantity < 1) {
            message.textContent = "Please fill in all fields correctly.";
            return;
        }

        message.textContent = "Placing your order...";

        try {
            const response = await fetch("/place-order", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    name: name,
                    phone: phone,
                    address: address,
                    food: food,
                    quantity: quantity
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Could not place your order.");
            }

            message.textContent =
                "Thank you, " + name +
                "! Your order was placed successfully. Order ID: " +
                result.order_id + ". Total: ₹" +
                Number(result.total).toFixed(2) +
                ". You can track your order below.";

            document.getElementById("trackOrderId").value =
                result.order_id;

            document.getElementById("orderForm").reset();
            document.getElementById("food").value = "";
            selectedPrice = 0;
            calculateTotal();

            document.getElementById("tracking").scrollIntoView({
                behavior: "smooth"
            });

        } catch (error) {
            message.textContent = error.message ||
                "Could not connect to the server. Please try again.";
        }
    }
);

// Track an order using its ID
document.getElementById("trackingForm").addEventListener(
    "submit",
    async function(event) {
        event.preventDefault();

        const orderId = document.getElementById("trackOrderId").value;
        const resultBox = document.getElementById("trackingResult");

        resultBox.textContent = "Checking your order...";

        try {
            const response = await fetch(
                "/track-order/" + encodeURIComponent(orderId)
            );

            const order = await response.json();

            if (!response.ok) {
                throw new Error(order.error || "Could not find this order.");
            }

            resultBox.replaceChildren();

            const heading = document.createElement("h3");
            heading.textContent = "Order #" + order.order_id;

            const details = [
                "Food: " + order.item_name,
                "Quantity: " + order.quantity,
                "Total: ₹" + Number(order.total_amount).toFixed(2),
                "Order status: " + order.status,
                "Delivery status: " + order.delivery_status,
                "Delivery partner: " +
                    (order.delivery_partner || "Not assigned yet"),
                "Partner phone: " +
                    (order.partner_phone || "Not available yet")
            ];

            resultBox.appendChild(heading);

            details.forEach(function(detail) {
                const paragraph = document.createElement("p");
                paragraph.textContent = detail;
                resultBox.appendChild(paragraph);
            });

        } catch (error) {
            resultBox.textContent =
                error.message || "Unable to check your order.";
        }
    }
);


