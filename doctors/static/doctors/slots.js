const panel = document.querySelector("[data-doctor]");
const statusText = panel.querySelector("#availability");
const retry = panel.querySelector("#retry");
const times = panel.querySelector(".times");
const booking = panel.querySelector("form");
const submit = booking?.querySelector("[type=submit]");
const formatTime = new Intl.DateTimeFormat("en-GB", {
    dateStyle: "medium", timeStyle: "short", timeZone: "Asia/Tehran"
});
const endpoint = panel.dataset.times || panel.dataset.reserve.replace(
    /reserve\/0\/$/, "doctors/" + panel.dataset.doctor + "/free-times"
);

async function loadTimes() {
    retry.hidden = true;
    statusText.textContent = "Checking availability…";
    times.replaceChildren();
    if (submit) submit.disabled = true;
    try {
        const response = await fetch(endpoint, {cache: "no-store"});
        if (!response.ok) throw new Error();
        const data = await response.json();
        if (String(data.doctor_id) !== panel.dataset.doctor || !Array.isArray(data.slots)) throw new Error();
        const choices = document.createDocumentFragment();
        for (const slot of data.slots) {
            if (!Number.isSafeInteger(slot.id) || slot.id <= 0) throw new Error();
            const choice = document.createElement(booking ? "label" : "span");
            if (booking) {
                const radio = document.createElement("input");
                radio.type = "radio";
                radio.name = "slot";
                radio.value = slot.id;
                radio.required = true;
                choice.append(radio);
            }
            choice.append(formatTime.format(new Date(slot.date_time)));
            choices.append(choice);
        }
        times.append(choices);
        statusText.textContent = data.slots.length ? "Times shown in Tehran time" : "No upcoming times available.";
    } catch {
        statusText.textContent = "We couldn’t load available times.";
        retry.hidden = false;
    }
}

booking?.addEventListener("change", () => {
    submit.disabled = !times.querySelector(":checked");
});
booking?.addEventListener("submit", event => {
    const selected = times.querySelector(":checked");
    if (!selected || submit.disabled) {
        event.preventDefault();
        return;
    }
    booking.action = panel.dataset.reserve.replace(/\/0\/$/, "/" + selected.value + "/");
    submit.disabled = true;
});
retry.addEventListener("click", loadTimes);
window.addEventListener("pageshow", event => {
    if (event.persisted) loadTimes();
});
loadTimes();
