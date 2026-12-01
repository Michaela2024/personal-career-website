console.log("JavaScript loaded");

const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#main-navigation");

document.documentElement.classList.add("js");

menuToggle.addEventListener("click", () => {
    const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";

    menuToggle.setAttribute("aria-expanded", !isExpanded);
    navigation.classList.toggle("is-open");
});
const logoToggle = document.querySelector(".logo-toggle");
const logoGrid = document.querySelector(".logo-grid");

if (logoToggle && logoGrid) {
    logoToggle.addEventListener("click", () => {
        const isPaused = logoGrid.classList.toggle("is-paused");

        logoToggle.textContent = isPaused
            ? "Resume animation"
            : "Pause animation";
    });
}// Capability card interaction

const capabilityCards = document.querySelectorAll(".capability-card");

capabilityCards.forEach((card) => {
    const flipButton = card.querySelector(".card-flip");
    const returnButton = card.querySelector(".card-return");

    flipButton.addEventListener("click", () => {
        card.classList.add("is-flipped");
    });
    returnButton.addEventListener("click", () => {
        card.classList.remove("is-flipped")
});
});