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

const projects = [
    {
        "name": "Personal Career Website",
        "question": "How can a product leader use AI-assisted development to build and maintain a digital product while developing independent engineering capabilities?",
        "cat": "Web development · Product engineering · AI-assisted development",
        "tech": "HTML · CSS · JavaScript · Python · pytest · Selenium · Git · GitHub Pages",
        "desc": "Designed, developed and deployed a responsive professional portfolio from scratch, taking ownership of the entire product development lifecycle, from audience research and requirements through to implementation, testing and deployment.",
        "decision": "Chose a lightweight static architecture, a reusable design system and a risk-based approach to automated testing. Prioritised accessibility, maintainability, performance and discoverability without introducing unnecessary technical complexity.",
        "learning": "AI accelerates implementation, but understanding the underlying technology remains essential for making sound architectural decisions, diagnosing defects, managing technical debt and determining where automation genuinely adds value.",
        "url": "https://github.com/Michaela2024/personal-career-website"
    },
    {
        "name": "Competitor Watch",
        "question": "Can an AI agent distinguish meaningful competitor developments from marketing claims?",
        "cat": "Agentic AI · MCP · Competitive intelligence",
        "tech": "Python · Claude Agent SDK · MCP · SQLite · Streamlit",
        "desc": "Tracks competitor announcements, highlights changes since the last review and supports evidence-led investigation of important developments.",
        "decision": "Kept filtering and review snapshots deterministic in SQLite; used constrained MCP database tools for on-demand Claude investigations. Reused saved reports to control API costs.",
        "learning": "The value of agentic AI is not another summary: it is the ability to examine historical evidence, separate claims from interpretation and expose uncertainty.",
        "url": "https://github.com/Michaela2024/competitor-watch",
        "visual": "Competitor review and evidence investigation",
        "video": "competitor-watch.mp4"
    },
    {
        "name": "SalesCoach",
        "question": "Can AI deliver useful, consistent coaching?",
        "cat": "Evaluation · Multi-agent",
        "tech": "Django · Gemini · Web Speech API",
        "desc": "Simulates challenging customer conversations, scores responses against an observable-behaviour rubric and offers targeted coaching.",
        "decision": "Separated scenario generation from judging; consolidated coaching into the judge to reduce latency. Calibrated scoring before implementation.",
        "learning": "Generating feedback is relatively straightforward; making assessments consistent requires explicit behavioural criteria and calibration.",
        "url": "https://github.com/Michaela2024/salescoach",
        "visual": "Scorecard and coaching feedback",
        "poster": "SalesCoach_LinkedIn_30-07.jpg",
        "video": "salescoach.mp4"
    },
    {
        "name": "Le Comte de Monte-Cristo",
        "question": "Can AI generate trustworthy learning activities from source material?",
        "cat": "Grounding · Retrieval",
        "tech": "Python · Streamlit · FAISS · Gemini",
        "desc": "Generates French reading-comprehension questions and checks that answers can be grounded in the source passage.",
        "decision": "Investigated cross-lingual retrieval failures and added a groundedness check rather than relying on prompt instructions alone.",
        "learning": "Fluent answers are not necessarily grounded answers. Retrieval and evaluation need to be assessed separately.",
        "url": "https://github.com/Michaela2024/french-reading-comprehension",
        "visual": "Reading passage and comprehension workflow",
        "poster": "monte-cristo.jpg",
        "video": "monte-cristo.mp4"
    },
    {
        "name": "HubSpot Customer Assistant",
        "question": "When should an AI assistant answer, and when should it escalate?",
        "cat": "RAG · Faithfulness",
        "tech": "Streamlit · LangChain · FAISS · Gemini",
        "desc": "Answers customer enquiries using publicly available HubSpot documentation, with escalation when answers cannot be verified.",
        "decision": "Used deterministic intent routing and a second model call for claim-level faithfulness; measured routing, retrieval and response quality separately.",
        "learning": "Answer quality isn’t enough: the system needs to establish whether its claims are supported by available evidence.",
        "url": "https://github.com/Michaela2024/hubspot-customer-assistant",
        "visual": "HubSpot Customer Assistant interface",
        "poster": "hubspot.jpg"
    },
    {
        "name": "Product Analytics Agent",
        "question": "Can product managers interrogate data through natural language without losing control?",
        "cat": "Agentic AI · MCP",
        "tech": "Claude Haiku · FastMCP · SQLite · Streamlit",
        "desc": "Answers natural-language product analytics questions by choosing tools, analysing synthetic metrics and returning charts.",
        "decision": "Used constrained, auditable tools instead of allowing arbitrary model-generated SQL. Exposed tool calls for transparency.",
        "learning": "Constrained tools and visible execution make agentic analytics more inspectable than unrestricted query generation.",
        "url": "https://github.com/Michaela2024/product-analytics-agent",
        "visual": "Agent tool calls and analytics chart",
        "poster": "Product_Analytics_Agent_.jpg",
        "video": "product-analytics.mp4"
    },
    {
        "name": "Literary Chat",
        "question": "Can AI create engaging fictional conversations while remaining faithful to the source?",
        "cat": "RAG · Conversational UX",
        "tech": "Django · LangChain · FAISS · Google TTS",
        "desc": "Lets readers converse with literary characters. Relevant passages from classic novels inform original, imaginative responses generated in character.",
        "decision": "Combined semantic retrieval with creative generation, exploring the balance between character authenticity and fidelity to the source. Added speech input and audio playback.",
        "learning": "Creative freedom and source fidelity are competing design objectives that require deliberate product choices.",
        "url": "https://github.com/Michaela2024/literary_chat",
        "visual": "Character conversation interface",
        "poster": "literary-chat.jpg",
        "video": "literary-chat.mp4"
    },
    {
        "name": "SpanishChat",
        "question": "When should language learning be structured, and when should it become conversational?",
        "cat": "Scaffolded learning · Generative AI",
        "tech": "Django · Google Gemini · Audio playback",
        "desc": "Guides beginners from listening to Spanish vocabulary, through constructing and hearing simple phrases, to practising in a realistic AI conversation with contextual feedback.",
        "decision": "Kept early practice structured and predictable, introducing generative AI where flexible dialogue adds educational value. Feedback quality and learning outcomes remain areas for evaluation.",
        "learning": "Structured practice provides scaffolding; generative conversation becomes valuable when learners are ready for more flexibility.",
        "url": "https://github.com/Michaela2024/Spanish-conversation",
        "visual": "Spanish café conversation and language feedback",
        "poster": "spanishchat.jpg",
        "video": "spanishchat.mp4"
    },
    {
        "name": "Three Amigos",
        "question": "Can AI improve specifications, not just produce them faster?",
        "cat": "AI-assisted product discovery · Specification",
        "tech": "AI agents · Product specification · Review",
        "desc": "A spec-writing workflow that generates a feature specification, supports structured review and creates product-management artefacts.",
        "decision": "Separates initial specification generation from review and assumption/risk analysis, making open questions visible before development.",
        "learning": "The value lies in exposing assumptions, ambiguities and risks for review, rather than simply generating polished documents.",
        "url": "https://github.com/Michaela2024",
        "visual": "Specification and review workflow",
        "poster": "Three_Amigos_final.jpg",
        "video": "three-amigos.mp4"
    },
    {
        "name": "European City Trip Planner",
        "question": "Where does generative AI add value in a personalised recommendation product?",
        "cat": "Recommendation systems · Explainable AI",
        "tech": "Django · Python · SQLite · Google Gemini",
        "desc": "Recommends three European city breaks from 24 curated destinations using structured traveller preferences, then generates a personalised explanation for the leading recommendation.",
        "decision": "Kept ranking deterministic and inspectable, with weighted criteria for budget, interests, language, season, transport and UNESCO heritage. Used Gemini for the top recommendation’s explanation rather than allowing the model to determine the rankings.",
        "learning": "Transparent scoring makes trade-offs visible and allows travellers to explore different priorities. Explanation quality was evaluated separately from recommendation relevance; transport estimates remain heuristic.",
        "url": "https://github.com/Michaela2024/Travel-planner",
        "visual": "City recommendations and preference-based ranking",
        "video": "european-city-trip-planner.mp4"
    }
];

const projectGrid = document.querySelector("#ai-project-cards");
const demoBase = "https://michaela2024.github.io/ai-product-portfolio/";

// Escape text before inserting it into HTML.
const escapeHTML = (value) => String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
}[character]));

if (projectGrid) {
    projectGrid.innerHTML = projects.map((project) => `
        <article class="ai-project">
            <div class="ai-project-content">
                <p class="ai-eyebrow">${escapeHTML(project.cat)}</p>
                <h3>${escapeHTML(project.name)}</h3>
                <p>${escapeHTML(project.desc)}</p>
                <p><strong>Product decision:</strong> ${escapeHTML(project.decision)}</p>
                <p class="ai-tech"><strong>Built with:</strong> ${escapeHTML(project.tech)}</p>
            </div>
            <div class="ai-project-insight">
                <p class="ai-eyebrow">Product question</p>
                <p class="ai-question">${escapeHTML(project.question)}</p>
                <p class="ai-eyebrow">Key learning</p>
                <p>${escapeHTML(project.learning)}</p>
            </div>
            <div class="ai-project-links">
                ${project.video ? `<a href="${demoBase}${encodeURIComponent(project.video)}" target="_blank" rel="noopener">Watch recorded demo (new tab)</a>` : ""}
                <a href="${escapeHTML(project.url)}" target="_blank" rel="noopener">${project.name === "Three Amigos" ? "GitHub profile" : "View GitHub project"} (new tab)</a>
            </div>
        </article>
    `).join("");
}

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
