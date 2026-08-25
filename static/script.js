// ============================
// Inventory Management System
// script.js
// ============================

// Confirm before deleting a product
function confirmDelete() {
    return confirm("Are you sure you want to delete this product?");
}

// Validate Add/Edit Product Form
document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function (e) {

            const productName = document.querySelector(
                'input[name="product_name"]'
            );

            const category = document.querySelector(
                'input[name="category"]'
            );

            const price = document.querySelector(
                'input[name="price"]'
            );

            const quantity = document.querySelector(
                'input[name="quantity"]'
            );

            const supplier = document.querySelector(
                'input[name="supplier"]'
            );

            // Skip validation on search page
            if (!productName) return;

            if (productName.value.trim() === "") {
                alert("Product Name is required.");
                e.preventDefault();
                return;
            }

            if (category.value.trim() === "") {
                alert("Category is required.");
                e.preventDefault();
                return;
            }

            if (supplier.value.trim() === "") {
                alert("Supplier is required.");
                e.preventDefault();
                return;
            }

            if (parseFloat(price.value) <= 0) {
                alert("Price must be greater than 0.");
                e.preventDefault();
                return;
            }

            if (parseInt(quantity.value) < 0) {
                alert("Quantity cannot be negative.");
                e.preventDefault();
                return;
            }

        });

    }

});