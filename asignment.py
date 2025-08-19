import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")
clock = pygame.time.Clock()

# Colours
WHITE =(255, 255, 255)
BLUE = (0, 0, 255)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Background
background = pygame.image.load("MarioBackgroundPNG.png")

# Paddle
paddle = pygame.Rect(WIDTH //2 - 60, HEIGHT - 300, 120, 15)
paddle_speed = 7

# Ball
ball = pygame.Rect(WIDTH//2 - 10, HEIGHT//2, 20, 20)
ball_speed = [4, -4]

# Bricks
brick_rows = 5
bricks_cols  = 8
brick_width = 80
bricks_height = 30
bricks = []

for row in range(brick_rows):
    for col in range(bricks_cols):
        brick = pygame.Rect(col * (brick_width + 10) + 35, row * (bricks_height + 10) + 50, brick_width, bricks_height)
        bricks.append(brick)

# Fonts
font = pygame.font.SysFont(None, 48)
score_font = pygame.font.SysFont(None, 36)

# Game state
win = False
game_over = False
score = 0

# Game loop
while True:
    screen.fill(BLACK)
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.quit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left