import pygame
from road import Road
from car import Car
from traffic_manager import TrafficManager
from settings import GAME_SPEED

pygame.init()

# ---------------- Window ----------------
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Self-Driving Car Simulator")

# ---------------- Fonts ----------------
font = pygame.font.SysFont(None, 60)
hud_font = pygame.font.SysFont(None, 30)
restart_font = pygame.font.SysFont(None, 35)

# ---------------- Game Objects ----------------
road = Road()
car = Car()
traffic_manager = TrafficManager()


# ---------------- Reset Game ----------------
def reset_game():
    global car, traffic_manager
    global game_over, paused
    global distance, score

    car = Car()
    traffic_manager = TrafficManager()

    game_over = False
    paused = False

    distance = 0
    score = 0


# ---------------- Game Variables ----------------
running = True
game_over = False
paused = False

distance = 0
score = 0

# ---------------- Game Loop ----------------
while running:

    # ---------- Events ----------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Toggle AI
            if event.key == pygame.K_a:
                car.ai_mode = not car.ai_mode
                print("AI Mode:", car.ai_mode)

            # Pause
            if event.key == pygame.K_p and not game_over:
                paused = not paused

            # Restart
            if event.key == pygame.K_r and game_over:
                reset_game()

    # ---------- Background ----------
    screen.fill((34, 177, 76))

    # ---------- Game Logic ----------
    if not game_over and not paused:

        road.update()

        traffic_manager.move()

        car.move(traffic_manager.get_cars())

        distance += GAME_SPEED
        score = distance // 10

        # Collision Detection
        for traffic in traffic_manager.get_cars():

            if car.get_rect().colliderect(traffic.get_rect()):
                print("💥 Collision!")
                game_over = True

    # ---------- Draw ----------
    road.draw(screen)
    traffic_manager.draw(screen)
    car.draw(screen)

    # HUD
    distance_text = hud_font.render(
        f"Distance: {distance} m",
        True,
        (255, 255, 255)
    )

    score_text = hud_font.render(
        f"Score: {score}",
        True,
        (255, 255, 255)
    )

    speed_text = hud_font.render(
        f"Speed: {GAME_SPEED}",
        True,
        (255, 255, 255)
    )

    mode = "ON" if car.ai_mode else "OFF"

    mode_text = hud_font.render(
        f"AI Mode: {mode}",
        True,
        (255, 255, 255)
    )

    screen.blit(distance_text, (10, 10))
    screen.blit(score_text, (10, 40))
    screen.blit(speed_text, (10, 70))
    screen.blit(mode_text, (10, 100))

    # ---------- Pause ----------
    if paused:
        pause_text = font.render(
            "PAUSED",
            True,
            (255, 255, 0)
        )

        screen.blit(pause_text, (250, 250))

    # ---------- Game Over ----------
    if game_over:

        over_text = font.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )

        restart_text = restart_font.render(
            "Press R to Restart",
            True,
            (255, 255, 255)
        )

        screen.blit(over_text, (190, 220))
        screen.blit(restart_text, (230, 300))

    pygame.display.update()

pygame.quit()