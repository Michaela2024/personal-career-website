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
}