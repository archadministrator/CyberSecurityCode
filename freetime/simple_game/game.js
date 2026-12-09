const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const player = {
    width: 30,
    height: 30,
    x: 100,
    y: 300,
    color: "red",

    speed: 5,
    velocityY: 0,
    jumpForce: -10,
    gravity: 0.5,

    onGround: false
}

const platforms = [
    [50,300,100,20],
    [200,350,100,20],
    [450,200,80,20],
    [430,470,70,20],
    [610,430,100,20],
    [710,530,100,20]
]

const keys = {}

document.addEventListener("keydown", (event) => {
    keys[event.key.toLowerCase()] = true;
})

document.addEventListener("keyup", (event) => {
    keys[event.key.toLowerCase()] = false;
})


function updatePlayer(){
    if (keys["arrowleft"]){
        player.x -= player.speed;
    }
    if (keys["arrowright"]){
        player.x += player.speed;
    }

    if ((keys["arrowup"] || keys[" "]) && player.onGround) {
        player.velocityY = player.jumpForce;
        player.onGround = false;
    }

    player.velocityY += player.gravity;
    player.y += player.velocityY;

    const groundY = canvas.height - 50;

    if (player.y <= 0){
        player.y = 0;
        player.velocityY = 0;
    } //TOP
    if (player.y + player.height >= groundY) {
        player.y = groundY - player.height;
        player.velocityY = 0;
        player.onGround = true;
    } //BOTTOM
    if (player.x < 0){
        player.x = 0;
    } //LEFT
    if (player.x >= canvas.width - player.width){
        player.x = canvas.width - player.width;
    } //RIGHT

    checkPlatformCollision();
}

function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = "green";
    ctx.fillRect(0, canvas.height-50, canvas.width, 50);
  
    platforms.forEach(platform => {
        ctx.fillStyle = "green";
        ctx.fillRect(platform[0], platform[1], platform[2], platform[3])
    })

    ctx.fillStyle = player.color;
    ctx.fillRect(player.x, player.y, player.width, player.height);
}

function checkPlatformCollision(){
    platforms.forEach(platform => {
        const horizontalCollision = (platform[0] <= player.x + player.width <= platform[0] + platform[3]) && (platform[2] <= player.y <= platform[2] + platform[4]);
        if (horizontalCollision){
            console.log("Collision!")
        }

    })
}

function gameLoop(){
    updatePlayer();
    draw();
    requestAnimationFrame(gameLoop);
}

gameLoop()