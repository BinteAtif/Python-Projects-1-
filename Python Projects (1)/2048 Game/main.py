import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 400, 500
GRID_SIZE = 4
TILE_SIZE = 90
MARGIN = 10

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048 Game")

FONT = pygame.font.SysFont("arial", 32)
SMALL_FONT = pygame.font.SysFont("arial", 20)

colors = {
    0: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
score = 0

def add_tile():
    empty = [(r, c) for r in range(GRID_SIZE) for c in range(GRID_SIZE) if grid[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        grid[r][c] = 2 if random.random() < 0.9 else 4

def compress(row):
    new = [i for i in row if i != 0]
    new += [0] * (GRID_SIZE - len(new))
    return new

def merge(row):
    global score
    for i in range(GRID_SIZE - 1):
        if row[i] == row[i + 1] and row[i] != 0:
            row[i] *= 2
            score += row[i]
            row[i + 1] = 0
    return row

def move_left():
    global grid
    new_grid = []
    for row in grid:
        row = compress(row)
        row = merge(row)
        row = compress(row)
        new_grid.append(row)
    grid = new_grid

def move_right():
    global grid
    grid = [list(reversed(row)) for row in grid]
    move_left()
    grid = [list(reversed(row)) for row in grid]

def transpose():
    global grid
    grid = [list(row) for row in zip(*grid)]

def move_up():
    transpose()
    move_left()
    transpose()

def move_down():
    transpose()
    move_right()
    transpose()

def draw():
    screen.fill((250, 248, 239))
    score_text = FONT.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            value = grid[r][c]
            x = c * (TILE_SIZE + MARGIN) + MARGIN
            y = r * (TILE_SIZE + MARGIN) + 80
            pygame.draw.rect(screen, colors[value], (x, y, TILE_SIZE, TILE_SIZE))
            if value:
                text = FONT.render(str(value), True, (0, 0, 0))
                screen.blit(
                    text,
                    text.get_rect(center=(x + TILE_SIZE // 2, y + TILE_SIZE // 2))
                )

    pygame.display.update()

add_tile()
add_tile()

clock = pygame.time.Clock()

while True:
    draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            old_grid = [row[:] for row in grid]

            if event.key == pygame.K_LEFT:
                move_left()
            elif event.key == pygame.K_RIGHT:
                move_right()
            elif event.key == pygame.K_UP:
                move_up()
            elif event.key == pygame.K_DOWN:
                move_down()

            if grid != old_grid:
                add_tile()

    clock.tick(60)
