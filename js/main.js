console.log("JavaScript loaded");

const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#main-navigation");

document.documentElement.classList.add("js");

menuToggle.addEventListener("click", () => {
    const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";

    menuToggle.setAttribute("aria-expanded", !isExpanded);
    navigation.classList.toggle("is-open");
});


// Share current page

const shareButton = document.querySelector("#share-button");

if (shareButton) {
    const canonicalLink = document.querySelector(
        'link[rel="canonical"]'
    );

    const shareUrl = canonicalLink
        ? canonicalLink.href
        : window.location.href;

    const shareData = {
        title: document.title,
        text: document.querySelector('meta[name="description"]')?.content
            || document.title,
        url: shareUrl
    };

    // Accessible feedback for visitors
    const shareStatus = document.createElement("span");
    shareStatus.className = "visually-hidden";
    shareStatus.setAttribute("role", "status");
    shareStatus.setAttribute("aria-live", "polite");
    document.querySelector("header").appendChild(shareStatus);

    shareButton.addEventListener("click", async () => {
        if (navigator.share) {
            try {
                await navigator.share(shareData);
                return;
            } catch (error) {
                if (error.name === "AbortError") {
                    return;
                }
            }
        }

        try {
            await navigator.clipboard.writeText(shareUrl);
            shareStatus.textContent = "Page link copied to clipboard.";
        } catch (error) {
            window.prompt("Copy this link to share:", shareUrl);
        }
    });
}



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

// Capability card interaction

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

const skillsLink = document.querySelector('a[href="#technical-skills"]');
const skillsDetails = document.querySelector("#technical-skills");

if (skillsLink && skillsDetails) {
    skillsLink.addEventListener("click", (event) => {
        event.preventDefault();

        skillsDetails.open = true;

        skillsDetails.scrollIntoView({
            behavior: "instant",
            block: "start"
        });

        skillsDetails.querySelector("summary").focus({
            preventScroll: true
        });
    });
}
        // Newsletter archive

const newsletterEditions = document.querySelectorAll(".newsletter-edition");
const newsletterControls = document.querySelector(".newsletter-controls");
const newsletterCount = document.querySelector("#newsletter-count");
const loadMoreButton = document.querySelector("#load-more-editions");

if (newsletterEditions.length > 0 &&
    newsletterControls &&
    newsletterCount &&
    loadMoreButton) {

    const batchSize = 6;
    let visibleCount = Math.min(
        batchSize,
        newsletterEditions.length
    );

    // Update edition visibility, count, and button
    function updateNewsletterArchive() {
        newsletterEditions.forEach((edition, index) => {
            edition.hidden = index >= visibleCount;
        });

        newsletterCount.textContent =
            `Showing ${visibleCount} of ${newsletterEditions.length} editions`;

        loadMoreButton.hidden =
            visibleCount >= newsletterEditions.length;
    }

    // Initialise the newsletter archive
    newsletterControls.hidden = false;
    updateNewsletterArchive();

    // Reveal additional editions
    loadMoreButton.addEventListener("click", () => {
        visibleCount = Math.min(
            visibleCount + batchSize,
            newsletterEditions.length
        );

        updateNewsletterArchive();
    });
}
