import random

import pygame

GW, GH = 16, 16
CELL = 20
MOVE_MS = 180
W, H = GW * CELL, GH * CELL


def main() -> None:
    pygame.init()
    pygame.display.set_caption("pygame-snake-demo")
    screen = pygame.display.set_mode((W, H))
    clock = pygame.time.Clock()

    snake: list[tuple[int, int]] = []
    dir_x, dir_y = 1, 0
    next_dx, next_dy = 1, 0
    food = (0, 0)
    acc = 0
    game_over = False

    def spawn_food() -> None:
        nonlocal food, game_over
        used = {f"{x},{y}" for x, y in snake}
        free: list[tuple[int, int]] = []
        for x in range(GW):
            for y in range(GH):
                k = f"{x},{y}"
                if k not in used:
                    free.append((x, y))
        if not free:
            game_over = True
            return
        food = random.choice(free)

    def reset() -> None:
        nonlocal dir_x, dir_y, next_dx, next_dy, acc, game_over
        cx, cy = GW // 2, GH // 2
        snake.clear()
        snake.extend([(cx, cy), (cx - 1, cy), (cx - 2, cy)])
        dir_x, dir_y = 1, 0
        next_dx, next_dy = 1, 0
        acc = 0
        game_over = False
        spawn_food()

    reset()

    running = True
    while running:
        dt = clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_SPACE:
                        reset()
                    continue
                if event.key in (pygame.K_UP, pygame.K_w) and not (
                    dir_x == 0 and dir_y == 1
                ):
                    next_dx, next_dy = 0, -1
                if event.key in (pygame.K_DOWN, pygame.K_s) and not (
                    dir_x == 0 and dir_y == -1
                ):
                    next_dx, next_dy = 0, 1
                if event.key in (pygame.K_LEFT, pygame.K_a) and not (
                    dir_x == 1 and dir_y == 0
                ):
                    next_dx, next_dy = -1, 0
                if event.key in (pygame.K_RIGHT, pygame.K_d) and not (
                    dir_x == -1 and dir_y == 0
                ):
                    next_dx, next_dy = 1, 0

        if not game_over:
            acc += dt
            if acc >= MOVE_MS:
                acc = 0
                dir_x, dir_y = next_dx, next_dy
                hx, hy = snake[0]
                nh = (hx + dir_x, hy + dir_y)
                if nh[0] < 0 or nh[0] >= GW or nh[1] < 0 or nh[1] >= GH:
                    game_over = True
                else:
                    hit = False
                    for i in range(len(snake) - 1):
                        if snake[i] == nh:
                            hit = True
                            break
                    if hit:
                        game_over = True
                    else:
                        eat = nh[0] == food[0] and nh[1] == food[1]
                        snake.insert(0, nh)
                        if eat:
                            spawn_food()
                        else:
                            snake.pop()

        screen.fill((20, 24, 32))
        s = int(CELL * 0.92)
        for i, (px, py) in enumerate(snake):
            color = (51, 255, 85) if i == 0 else (51, 166, 64)
            pygame.draw.rect(screen, color, (px * CELL, py * CELL, s, s))
        pygame.draw.rect(
            screen, (255, 64, 51), (food[0] * CELL, food[1] * CELL, s, s)
        )
        if game_over:
            font = pygame.font.SysFont(None, 28)
            surf = font.render("Game Over - Space", True, (255, 255, 255))
            screen.blit(surf, (10, 10))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
