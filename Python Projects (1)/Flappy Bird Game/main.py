import pygame
import random
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
BROWN = (139, 69, 19)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Fonts
FONT = pygame.font.SysFont("arial", 32)

# Bird
bird = pygame.Rect(50, HEIGHT//2, 34, 24)
gravity = 0.35    # slower fall
flap_strength = -6
bird_velocity = 0

# Pipes
pipe_width = 60
pipe_gap = 150
pipe_speed = 2  # slower scrolling
pipes = []

# Score
score = 0

# Event to spawn pipes
SPAWN_PIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWN_PIPE, 1500)

def create_pipe():
    height = random.randint(100, HEIGHT - pipe_gap - 100)
    top = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT - height - pipe_gap)
    pipes.append((top, bottom))

def draw():
    screen.fill(BLUE)  # sky background

    # Draw bird
    pygame.draw.rect(screen, (255, 255, 0), bird)

    # Draw pipes
    for top, bottom in pipes:
        pygame.draw.rect(screen, GREEN, top)
        pygame.draw.rect(screen, GREEN, bottom)

    # Draw ground
    pygame.draw.rect(screen, BROWN, (0, HEIGHT-50, WIDTH, 50))

    # Score
    score_text = FONT.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                bird_velocity = flap_strength

        if event.type == SPAWN_PIPE:
            create_pipe()

    # Bird physics
    bird_velocity += gravity
    bird.y += int(bird_velocity)

    # Move pipes
    for pipe in pipes:
        pipe[0].x -= pipe_speed
        pipe[1].x -= pipe_speed

    # Remove off-screen pipes & increase score
    for pipe in pipes[:]:
        if pipe[0].x + pipe_width < 0:
            pipes.remove(pipe)
            score += 1

    # Collision detection
    for pipe in pipes:
        if bird.colliderect(pipe[0]) or bird.colliderect(pipe[1]):
            pygame.quit()
            sys.exit()

    # Ground / ceiling collision
    if bird.y <= 0 or bird.y + bird.height >= HEIGHT - 50:
        pygame.quit()
        sys.exit()

    draw()
    clock.tick(FPS)
                   