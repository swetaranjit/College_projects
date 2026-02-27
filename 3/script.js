// Toggle Password Visibility
function togglePasswordVisibility() {
    const passwordInput = document.getElementById("password");
    if (passwordInput.type === "password") {
        passwordInput.type = "text";
    } else {
        passwordInput.type = "password";
    }
}

// Login Form Validation
const buyerLoginForm = document.getElementById("buyerLoginForm");
const sellerLoginForm = document.getElementById("sellerLoginForm");

function validateLoginForm(email, password, userType) {
    const emailPattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
    if (!emailPattern.test(email)) {
        alert(`Please enter a valid email address (e.g., example@domain.com).`);
        return false;
    }

    const passwordPattern = /^(?=.*\d).{8,}$/;
    if (!passwordPattern.test(password)) {
        alert(`Password must be at least 8 characters long and include at least one number.`);
        return false;
    }

    alert(`${userType} login successful!`);
    return true;
}

// Buyer Login
if (buyerLoginForm) {
    buyerLoginForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const email = buyerLoginForm.email.value;
        const password = buyerLoginForm.password.value;
        if (validateLoginForm(email, password, "Buyer")) {
            // Redirect will be added later
        }
    });
}

// Seller Login
if (sellerLoginForm) {
    sellerLoginForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const email = sellerLoginForm.email.value;
        const password = sellerLoginForm.password.value;
        if (validateLoginForm(email, password, "Seller")) {
            // Redirect will be added later
        }
    });
}

// Registration Handling
const buyerRegisterForm = document.getElementById("buyerRegisterForm");
const sellerRegisterForm = document.getElementById("sellerRegisterForm");

function validateRegisterForm(email, password, userType) {
    const emailPattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
    if (!emailPattern.test(email)) {
        alert(`Please enter a valid email address (e.g., example@domain.com).`);
        return false;
    }

    const passwordPattern = /^(?=.*\d).{8,}$/;
    if (!passwordPattern.test(password)) {
        alert(`Password must be at least 8 characters long and include at least one number.`);
        return false;
    }

    alert(`${userType} registration successful!`);
    return true;
}

// Buyer Registration
if (buyerRegisterForm) {
    buyerRegisterForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const email = buyerRegisterForm.email.value;
        const password = buyerRegisterForm.password.value;
        if (validateRegisterForm(email, password, "Buyer")) {
            // Redirect will be added later
        }
    });
}

// Seller Registration
if (sellerRegisterForm) {
    sellerRegisterForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const email = sellerRegisterForm.email.value;
        const password = sellerRegisterForm.password.value;
        if (validateRegisterForm(email, password, "Seller")) {
            // Redirect will be added later
        }
    });
}