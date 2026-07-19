import pygame
from road import Road
from car import Car
from traffic_manager import TrafficManager
from settings import GAME_SPEED
pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Self-Driving Car Simulator")

font = pygame.font.SysFont(None, 60)
hud_font=pygame.font.SysFont(None, 30)
road = Road()
car = Car()
traffic_manager = TrafficManager()

running = True
game_over = False
distance=0
score=0
while running:

    # ---------------- Events ----------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_a:
                car.ai_mode = not car.ai_mode
                print("AI Mode:", car.ai_mode)

    # -------------- Background --------------
    screen.fill((34, 177, 76))

    # -------------- Game Logic --------------
    if not game_over:

        traffic_manager.move()
        car.move(traffic_manager.get_cars())
        distance += GAME_SPEED
        score = distance//10
        
        # Collision Detection
        for traffic in traffic_manager.get_cars():
            if car.get_rect().colliderect(traffic.get_rect()):
                print("💥 Collision!")
                game_over = True

    # ---------------- Draw ----------------
    road.update()
    road.draw(screen)
    traffic_manager.draw(screen)
    car.draw(screen)
    distance_text = hud_font.render(f"Distance: {distance} m", True, (255, 255, 255))
    score_text = hud_font.render(f"Score: {score}", True, (255, 255, 255))
    speed_text = hud_font.render(f"Speed: {GAME_SPEED}", True, (255, 255, 255))

    mode = "ON" if car.ai_mode else "OFF"
    mode_text = hud_font.render(f"AI Mode: {mode}", True, (255, 255, 255))

    screen.blit(distance_text, (10, 10))
    screen.blit(score_text, (10, 40))
    screen.blit(speed_text, (10, 70))
    screen.blit(mode_text, (10, 100))
        # Center lane divider
    pygame.draw.rect(screen, (255, 255, 255), (395, 0, 10, 600))

    # Game Over Text
    if game_over:
        text = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text, (220, 250))

    pygame.display.update()

pygame.quit()