// =====================================
// SANTA'S WISHLIST - JAVASCRIPT
// =====================================

// CREATE MAGICAL SNOWFALL


function createSnowflakes() {
    const snowContainer = document.createElement("div");

    snowContainer.className = "snow-container";

    document.body.appendChild(snowContainer);

    const symbols = ["❄", "❅", "❆"];

    for (let i = 0; i < 25; i++) {
        const snowflake = document.createElement("span");

        snowflake.className = "snowflake";
        snowflake.textContent =
            symbols[Math.floor(Math.random() * symbols.length)];

        snowflake.style.left = Math.random() * 100 + "%";
        snowflake.style.animationDuration =
            (5 + Math.random() * 8) + "s";

        snowflake.style.animationDelay =
            (Math.random() * 8) + "s";

        snowflake.style.fontSize =
            (10 + Math.random() * 14) + "px";

        snowContainer.appendChild(snowflake);
    }
}

// WELCOME MESSAGE

function welcomeSanta() {
    console.log("Welcome to Santa's Wishlist! 🎅");
    console.log("May your Christmas be filled with magic! 🎄");
}

// INITIALIZE WEBSITE

document.addEventListener("DOMContentLoaded", function () {
    createSnowflakes();
    welcomeSanta();
});

// =====================================
// SANTA'S NICE OR NAUGHTY METER
// =====================================

function checkSantaStatus() {

    const score = Math.floor(Math.random() * 41) + 60;

    const meterFill = document.getElementById("meter-fill");
    const meterScore = document.getElementById("meter-score");
    const verdict = document.getElementById("santa-verdict");

    meterFill.style.width = score + "%";
    meterScore.textContent = score + " / 100";

    if (score >= 90) {
        verdict.textContent =
            "🌟 SUPER NICE! Santa has reserved the biggest gift for you!";
    }

    else if (score >= 80) {
        verdict.textContent =
            "🎄 Pretty Nice! Even the elves are impressed!";
    }

    else if (score >= 70) {
        verdict.textContent =
            "🎁 Mostly Nice! Santa is keeping one eye on you!";
    }

    else {
        verdict.textContent =
            "😈 A little Naughty! Better leave Santa some extra cookies!";
    }

    launchChristmasConfetti();
}

// =====================================
// CHRISTMAS MYSTERY BOX
// =====================================

function revealChristmasSurprise() {

    const surprises = [
        "🎅 Santa says: Stop adding gifts! My sleigh has a weight limit! 😂",

        "🦌 Rudolph says: I deserve a bonus for all this travelling!",

        "🍪 Breaking news: Santa has eaten all the cookies. Investigation ongoing!",

        "🎁 Your Christmas wish has been forwarded to the North Pole's management team!",

        "😂 Elf report: Someone has been very busy making wishlists!",

        "🎄 Christmas rule: More gifts, more magic, more happiness!",

        "🛷 Santa's GPS says: Destination — YOUR HOUSE!",

        "✨ Warning: Excessive Christmas excitement detected!"
    ];

    const randomIndex = Math.floor(Math.random() * surprises.length);

    document.getElementById("mystery-message").textContent =
        surprises[randomIndex];

    launchChristmasConfetti();
}

// =====================================
// RUDOLPH'S WISHLIST INSPECTION
// =====================================

function checkReindeerApproval() {

    const giftCount = document.querySelectorAll(".gift-card").length;

    const rating = document.getElementById("reindeer-rating");
    const comment = document.getElementById("reindeer-comment");

    if (giftCount === 0) {
        rating.textContent = "0 / 100";
        comment.textContent =
            "😴 Rudolph found an empty wishlist! He's gone back to sleep!";
        return;
    }

    let score = Math.min(100, 60 + giftCount * 8);

    rating.textContent = "⭐ " + score + " / 100";

    if (giftCount >= 6) {
        comment.textContent =
            "😂 Rudolph says: Is this a wishlist or the entire North Pole shopping list?!";
    }

    else if (giftCount >= 3) {
        comment.textContent =
            "🦌 Rudolph says: Impressive! I might need a bigger sleigh!";
    }

    else {
        comment.textContent =
            "🎁 Rudolph says: A lovely little wishlist! Keep dreaming!";
    }
}

// =====================================
// CHRISTMAS CONFETTI CELEBRATION
// =====================================

function launchChristmasConfetti() {

    const colors = ["#e8c779", "#c0392b", "#26834f", "#ffffff"];

    for (let i = 0; i < 70; i++) {

        const confetti = document.createElement("div");

        confetti.style.position = "fixed";
        confetti.style.left = Math.random() * 100 + "vw";
        confetti.style.top = "-15px";
        confetti.style.width = "9px";
        confetti.style.height = "12px";
        confetti.style.backgroundColor =
            colors[Math.floor(Math.random() * colors.length)];

        confetti.style.zIndex = "9999";
        confetti.style.pointerEvents = "none";
        confetti.style.borderRadius = "3px";

        document.body.appendChild(confetti);

        const duration = 2000 + Math.random() * 2000;

        const animation = confetti.animate([
            { transform: "translateY(0) rotate(0deg)", opacity: 1 },
            { transform: `translateY(100vh) rotate(${Math.random() * 900}deg)`, opacity: 0 }
        ], {
            duration: duration,
            easing: "ease-in",
            fill: "forwards"
        });

        animation.onfinish = function () {
            confetti.remove();
        };
    }
}
