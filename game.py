import pygame
import random
import os

pygame.init()

# ===== SCREEN =====
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Breakout Game Mod - Cuki Edition")

# ===== COLORS =====
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# ===== LOAD HIGHSCORE =====
if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as f:
        highscore = int(f.read())
else:
    highscore = 0

# ===== PADDLE =====
paddle_x = SCREEN_WIDTH // 2 - 50
paddle_y = SCREEN_HEIGHT - 30
paddle_width = 100
paddle_height = 10
paddle_speed = 7

# ===== BALL =====
ball_x = SCREEN_WIDTH // 2
ball_y = SCREEN_HEIGHT // 2
ball_radius = 7
ball_dx = 4   # Kecepatan standar (sudah diperbaiki)
ball_dy = -4

# ===== GAME VAR =====
score = 0
lives = 3
level = 1

# ===== BRICK SETUP =====
def create_bricks(level):
    bricks = []
    rows = 5 + (level - 1)  # Level nambah baris sedikit
    cols = 6

    for i in range(rows):
        for j in range(cols):
            brick_x = j * 100 + 25
            brick_y = i * 40 + 50
            bricks.append(pygame.Rect(brick_x, brick_y, 80, 20))
    return bricks

bricks = create_bricks(level)

# ===== FONT =====
font = pygame.font.SysFont("Arial", 24)

running = True
clock = pygame.time.Clock()

while running:
    screen.fill(BLACK)

    # ================= INPUT ==================
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle_x > 0:
        paddle_x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle_x < SCREEN_WIDTH - paddle_width:
        paddle_x += paddle_speed

    # ================= DRAW OBJECTS =================
    paddle = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)
    pygame.draw.rect(screen, BLUE, paddle)

    pygame.draw.circle(screen, WHITE, (ball_x, ball_y), ball_radius)

    for brick in bricks:
        pygame.draw.rect(screen, RED, brick)

    # ================= MOVE BALL ==================
    ball_x += ball_dx
    ball_y += ball_dy

    # Wall bounce
    if ball_x <= 0 or ball_x >= SCREEN_WIDTH:
        ball_dx = -ball_dx
    if ball_y <= 0:
        ball_dy = -ball_dy

    # ================= BALL HITS PADDLE ==================
    if paddle.collidepoint(ball_x, ball_y + ball_radius):
        ball_dy = -ball_dy

    # ================= BALL MISSED PADDLE ==================
    if ball_y >= SCREEN_HEIGHT:
        lives -= 1
        ball_x = SCREEN_WIDTH // 2
        ball_y = SCREEN_HEIGHT // 2
        ball_dx = 4
        ball_dy = -4

        if lives <= 0:
            # SAVE HIGHSCORE
            if score > highscore:
                highscore = score
                with open("highscore.txt", "w") as f:
                    f.write(str(highscore))

            # RESET GAME
            score = 0
            lives = 3
            level = 1
            bricks = create_bricks(level)

    # ================= BALL HITS BRICKS ==================
    for brick in bricks[:]:
        if brick.collidepoint(ball_x, ball_y - ball_radius):
            ball_dy = -ball_dy
            bricks.remove(brick)
            score += 1
            break   # PENTING: jangan dobel deteksi

    # ================= NEXT LEVEL ==================
    if len(bricks) == 0:
        level += 1

        if level > 3:  # 3 level doang
            if score > highscore:
                with open("highscore.txt", "w") as f:
                    f.write(str(highscore))

            level = 1
            score = 0

        # RESET LEVEL
        bricks = create_bricks(level)
        ball_x = SCREEN_WIDTH // 2
        ball_y = SCREEN_HEIGHT // 2

        # ================= FIX SPEED PER LEVEL ==================
        base_speed = 4 + (level - 1)  # Level1=4 | Level2=5 | Level3=6
        ball_dx = base_speed if ball_dx > 0 else -base_speed
        ball_dy = -base_speed

    # ================= TEXT UI ==================
    score_text = font.render(f"Score: {score}", True, WHITE)
    lives_text = font.render(f"Lives: {lives}", True, GREEN)
    level_text = font.render(f"Level: {level}", True, YELLOW)
    highscore_text = font.render(f"Highscore: {highscore}", True, BLUE)

    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 40))
    screen.blit(level_text, (500, 10))
    screen.blit(highscore_text, (400, 40))

    # ================= EVENT ==================
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
