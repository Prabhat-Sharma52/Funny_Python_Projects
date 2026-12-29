const canvas = document.getElementById("heavenCanvas");
const ctx = canvas.getContext("2d");

let score = 0;
let gameOver = false;
let animationId;

// Player (Angel)
const angel = {
    x: canvas.width / 2 - 18,
    y: canvas.height - 70,
    width: 36,
    height: 36,
    speed: 6.5,
    dx: 0
};

let darkClouds = [];
let goldenStars = [];
let bgClouds = [];

// Background decorative clouds
for (let i = 0; i < 6; i++) {
    bgClouds.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        size: 30 + Math.random() * 40,
        speed: 0.5 + Math.random() * 0.8
    });
}

// Controls
document.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft" || e.key === "a") angel.dx = -angel.speed;
    if (e.key === "ArrowRight" || e.key === "d") angel.dx = angel.speed;
});

document.addEventListener("keyup", (e) => {
    if (e.key === "ArrowLeft" || e.key === "a" || e.key === "ArrowRight" || e.key === "d") {
        angel.dx = 0;
    }
});

function spawnObjects() {
    // Dark Thunder Clouds (Obstacles)
    if (Math.random() < 0.045) {
        darkClouds.push({
            x: Math.random() * (canvas.width - 40),
            y: -30,
            radius: 16,
            speed: 3 + Math.random() * 3.5
        });
    }
    // Golden Stars / Halos (Points)
    if (Math.random() < 0.03) {
        goldenStars.push({
            x: Math.random() * (canvas.width - 20),
            y: -20,
            radius: 10,
            speed: 2.5
        });
    }
}

function drawAngel() {
    // Halo (Sar ke upar chamakta circle)
    ctx.beginPath();
    ctx.ellipse(angel.x + angel.width / 2, angel.y - 8, 12, 4, 0, 0, Math.PI * 2);
    ctx.strokeStyle = "#ffd700";
    ctx.lineWidth = 2.5;
    ctx.stroke();
    ctx.closePath();

    // Angel Body (Glowing White)
    ctx.fillStyle = "#ffffff";
    ctx.shadowBlur = 20;
    ctx.shadowColor = "#ffd700";
    ctx.fillRect(angel.x, angel.y, angel.width, angel.height);
    ctx.shadowBlur = 0;
}

function update() {
    if (gameOver) return;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw Background Soft White Clouds
    ctx.fillStyle = "rgba(255, 255, 255, 0.35)";
    for (let c of bgClouds) {
        c.y += c.speed;
        if (c.y > canvas.height + 40) {
            c.y = -40;
            c.x = Math.random() * canvas.width;
        }
        ctx.beginPath();
        ctx.arc(c.x, c.y, c.size, 0, Math.PI * 2);
        ctx.fill();
    }

    // Move Player
    angel.x += angel.dx;
    if (angel.x < 0) angel.x = 0;
    if (angel.x + angel.width > canvas.width) angel.x = canvas.width - angel.width;

    drawAngel();
    spawnObjects();

    // Update & Draw Dark Thunder Clouds (Obstacles)
    for (let i = 0; i < darkClouds.length; i++) {
        let dc = darkClouds[i];
        dc.y += dc.speed;

        ctx.beginPath();
        ctx.arc(dc.x, dc.y, dc.radius, 0, Math.PI * 2);
        ctx.fillStyle = "#3b4252";
        ctx.shadowBlur = 12;
        ctx.shadowColor = "#7b2cbf";
        ctx.fill();
        ctx.closePath();
        ctx.shadowBlur = 0;

        // Collision Check
        if (
            angel.x < dc.x + dc.radius &&
            angel.x + angel.width > dc.x - dc.radius &&
            angel.y < dc.y + dc.radius &&
            angel.y + angel.height > dc.y - dc.radius
        ) {
            endGame();
        }

        if (dc.y > canvas.height) {
            darkClouds.splice(i, 1);
            score += 1;
            document.getElementById("score").innerText = score;
            i--;
        }
    }

    // Update & Draw Golden Stars (Points)
    for (let i = 0; i < goldenStars.length; i++) {
        let star = goldenStars[i];
        star.y += star.speed;

        ctx.beginPath();
        ctx.arc(star.x, star.y, star.radius, 0, Math.PI * 2);
        ctx.fillStyle = "#ffd700";
        ctx.shadowBlur = 15;
        ctx.shadowColor = "#ffffff";
        ctx.fill();
        ctx.closePath();
        ctx.shadowBlur = 0;

        // Collect Star
        if (
            angel.x < star.x + star.radius &&
            angel.x + angel.width > star.x - star.radius &&
            angel.y < star.y + star.radius &&
            angel.y + angel.height > star.y - star.radius
        ) {
            score += 10;
            document.getElementById("score").innerText = score;
            goldenStars.splice(i, 1);
            i--;
        }
    }

    animationId = requestAnimationFrame(update);
}

function endGame() {
    gameOver = true;
    cancelAnimationFrame(animationId);
    document.getElementById("final-score").innerText = score;
    document.getElementById("game-over").style.display = "block";

    fetch('/save_score', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ score: score })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("high-score").innerText = data.high_score;
    });
}

function restartGame() {
    score = 0;
    darkClouds = [];
    goldenStars = [];
    gameOver = false;
    angel.x = canvas.width / 2 - 18;
    document.getElementById("score").innerText = score;
    document.getElementById("game-over").style.display = "none";
    update();
}

update();
