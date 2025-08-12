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

for row in range(bricks_row):