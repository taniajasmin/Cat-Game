import pygame
import os
import random

# Initialize Pygame
pygame.init()

# Set up the display
WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Cat Animation")

# Load animation frames (adjusted path to include TINY CAT SPRITE)
animation_frames = {
    "idle": [pygame.image.load(os.path.join("TINY CAT SPRITE", "01_Idle", f)).convert_alpha() for f in os.listdir(os.path.join("TINY CAT SPRITE", "01_Idle")) if f.endswith(".png")],
    "run": [pygame.image.load(os.path.join("TINY CAT SPRITE", "02_Run", f)).convert_alpha() for f in os.listdir(os.path.join("TINY CAT SPRITE", "02_Run")) if f.endswith(".png")],
    "jump": [pygame.image.load(os.path.join("TINY CAT SPRITE", "03_Jump", f)).convert_alpha() for f in os.listdir(os.path.join("TINY CAT SPRITE", "03_Jump")) if f.endswith(".png")],
    "hurt": [pygame.image.load(os.path.join("TINY CAT SPRITE", "04_Hurt", f)).convert_alpha() for f in os.listdir(os.path.join("TINY CAT SPRITE", "04_Hurt")) if f.endswith(".png")]
}
for key in animation_frames:
    for i, frame in enumerate(animation_frames[key]):
        animation_frames[key][i] = pygame.transform.scale(frame, (100, 100))  # Resize cat 

# Animate function
# def animate():
#     global current_frame, current_image, state, frame_count
#     frame_count += 1
#     if frame_count >= frame_delay:
#         frame_count = 0
#         current_frame = (current_frame + 1) % len(animation_frames[state])
#     current_image = animation_frames[state][current_frame]
# Animate function
def animate():
    global current_frame, current_image, state, frame_count
    frame_count += 1
    if frame_count >= frame_delay:
        frame_count = 0
        # Ensure current_frame stays within the bounds of the list
        current_frame = (current_frame + 1) % len(animation_frames[state]) if len(animation_frames[state]) > 0 else 0
    current_image = animation_frames[state][current_frame]


# Game objects
cat_x, cat_y = 350, 500
cat_speed = 5
jump_velocity = -15
gravity = 0.5
cat_y_velocity = 0
current_frame = 0
frame_delay = 5
frame_count = 0
state = "idle"
obstacles = []  # List to hold multiple obstacles
obstacle_speed = 3  # Base speed
speed_increase_rate = 0.001  # Speed increases by this amount per frame
score = 0
current_image = animation_frames[state][current_frame]

# Possible colors and sizes for obstacles
obstacle_colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255)]  # Red, Green, Blue, Yellow, Cyan
obstacle_sizes = [20, 25, 30, 35, 40]  # Different radii

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move cat
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and cat_x > 0:
        cat_x -= cat_speed
        state = "run"
    elif keys[pygame.K_RIGHT] and cat_x < WINDOW_WIDTH - 100:  # Adjusted for bigger cat
        cat_x += cat_speed
        state = "run"
    else:
        state = "idle"

    if keys[pygame.K_UP] and cat_y == 500:  # Jump only if cat is on the ground
        cat_y_velocity = jump_velocity
        state = "jump"

    # Apply gravity
    cat_y_velocity += gravity
    cat_y += cat_y_velocity
    if cat_y > 500:  # Stop cat at the ground level
        cat_y = 500
        cat_y_velocity = 0

    # Spawn new obstacles
    if random.random() < 0.02:  # 2% chance per frame to spawn a new obstacle
        obstacles.append({
            "x": random.randint(0, WINDOW_WIDTH - 50),
            "y": 0,
            "color": random.choice(obstacle_colors),
            "size": random.choice(obstacle_sizes)
        })

    # Move obstacles and increase speed over time
    obstacle_speed += speed_increase_rate
    for obstacle in obstacles[:]:
        obstacle["y"] += obstacle_speed
        if obstacle["y"] > WINDOW_HEIGHT:
            obstacles.remove(obstacle)
            score += 1

    # Collision check with dynamic obstacle size
    for obstacle in obstacles:
        if (cat_x + 100 > obstacle["x"] and cat_x < obstacle["x"] + obstacle["size"] and  # Cat's right side and obstacle's left side
            cat_y + 100 > obstacle["y"] and cat_y < obstacle["y"] + obstacle["size"]):    # Cat's bottom and obstacle's top
            state = "hurt"

    # Animate
    animate()

    # Draw
    screen.fill((0, 0, 0))  # Black background
    screen.blit(current_image, (cat_x, cat_y))
    for obstacle in obstacles:
        pygame.draw.circle(screen, obstacle["color"], (obstacle["x"] + obstacle["size"] // 2, obstacle["y"] + obstacle["size"] // 2), obstacle["size"] // 2)  # Variable size and color
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
