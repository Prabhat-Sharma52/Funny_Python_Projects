const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

let score = 0;
let gameOver = false;
let animationId;

// Player (Lost Soul)
const player = {
    x: canvas.width / 2 - 15,
    y: canvas.height - 60,
    width: 30,
    height: 30,
    speed: 6,
    dx: 0
};

let fireballs = [];
let souls = [];

// Keyboard Controls
document.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft" || e.key === "a") player.dx = -player.speed;
    if (e.key === "ArrowRight" || e.key === "d") player.dx = player.speed;
});

document.addEventListener("keyup", (e) => {
    if (e.key === "ArrowLeft" || e.key === "a" || e.key === "ArrowRight" || e.key === "d") {
        player.dx = 0;
    }
});

// Fireballs aur Souls generate karna
function spawnObjects() {
    if (Math.random() < 0.05) {
        fireballs.push({
            x: Math.random() * (canvas.width - 25),
            y: -25,
            radius: 12,
            speed: 3 + Math.random() * 4
        });
    }
    if (Math.random() < 0.02) {
        souls.push({
            x: Math.random() * (canvas.width - 20),
            y: -20,
            radius: 8,
            speed: 2.5
        });
    }
}

// Main Game Loop
function update() {
    if (gameOver) return;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Player Movement
    player.x += player.dx;
    if (player.x < 0) player.x = 0;
    if (player.x + player.width > canvas.width) player.x = canvas.width - player.width;

    // Draw Player
    ctx.fillStyle = "#ffffff";
    ctx.shadowBlur = 15;
    ctx.shadowColor = "#00ffff";
    ctx.fillRect(player.x, player.y, player.width, player.height);
    ctx.shadowBlur = 0;

    spawnObjects();

    // Update & Draw Fireballs
    for (let i = 0; i < fireballs.length; i++) {
        let fb = fireballs[i];
        fb.y += fb.speed;

        ctx.beginPath();
        ctx.arc(fb.x, fb.y, fb.radius, 0, Math.PI * 2);
        ctx.fillStyle = "#ffae00";
        ctx.shadowBlur = 15;
        ctx.shadowColor = "#ff0000";
        ctx.fill();
        ctx.closePath();
        ctx.shadowBlur = 0;

        // Collision Check
        if (
            player.x < fb.x + fb.radius &&
            player.x + player.width > fb.x - fb.radius &&
            player.y < fb.y + fb.radius &&
            player.y + player.height > fb.y - fb.radius
        ) {
            endGame();
        }

        if (fb.y > canvas.height) {
            fireballs.splice(i, 1);
            score += 1;
            document.getElementById("score").innerText = score;
        
          
        then 
         print ("player high score ")     
            document.print("high score")
            i--;
        }
    }

    // Update & Draw Blue Souls
    for (let i = 0; i < souls.length; i++) {
        let s = souls[i];
        s.y += s.speed;

        ctx.beginPath();
        ctx.arc(s.x, s.y, s.radius, 0, Math.PI * 2);
        ctx.fillStyle = "#00ffff";
        ctx.shadowBlur = 10;
        ctx.shadowColor = "#00ffff";
        ctx.fill();
        ctx.closePath();
        ctx.shadowBlur = 0;

        // Soul Collect Check
        if (
            player.x < s.x + s.radius &&
            player.x + player.width > s.x - s.radius &&
            player.y < s.y + s.radius &&
            player.y + player.height > s.y - s.radius
        ) {
            score += 10;
            document.getElementById("score").innerText = score;
            souls.splice(i, 1);
            i--;
        }
    }

    animationId = requestAnimationFrame(update);
}

// Game Over & Python Backend Score Save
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

// Restart Game
function restartGame() {
    score = 0;
    fireballs = [];
    souls = [];
    gameOver = false;
    player.x = canvas.width / 2 - 15;
    document.getElementById("score").innerText = score;
    document.getElementById("game-over").style.display = "none";
    update();
}

// Game Start
update();
