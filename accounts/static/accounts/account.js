for (const toggle of document.querySelectorAll(".toggle")) {
    const input = document.getElementById(toggle.getAttribute("aria-controls"));
    toggle.hidden = false;
    input.autocomplete = input.name === "password" ? "current-password" : "new-password";
    toggle.addEventListener("click", () => {
        const visible = input.type === "password";
        input.type = visible ? "text" : "password";
        toggle.textContent = visible ? "Hide" : "Show";
    });
}

for (const input of document.querySelectorAll('[name="phone"], [name="phone_or_email"], [name="identifier"]')) {
    input.placeholder = input.name === "phone" ? "+989121234567" : "+989121234567 or you@example.com";
    input.form.addEventListener("submit", () => {
        const number = input.value.trim().replace(/[ -]/g, "");
        if (/^09[0-9]{9}$/.test(number)) input.value = "+98" + number.slice(1);
    });
}

const limits = {medical_number: 10, university: 100};
for (const [name, limit] of Object.entries(limits)) {
    const input = document.querySelector('[name="' + name + '"]');
    if (input) input.maxLength = limit;
}

const newPassword = document.querySelector('[name="new_password"]');
if (newPassword) newPassword.minLength = 6;
