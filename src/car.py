import pygame
from sensor import Sensor
from brain import Brain


class Car:

    def __init__(self):

        self.width = 40
        self.height = 70

        # Starting position
        self.x = 380
        self.y = 500

        # Red color
        self.color = (255, 0, 0)

        # Movement speed
        self.speed = 5

        # AI components
        self.sensor = Sensor(self)
        self.brain = Brain()
        #start in manual mode:
        self.ai_mode = False

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.width, self.height)
        )

        # Draw sensor rays
        self.sensor.draw(screen)
    def get_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def move(self, traffic_cars):

        # 1. LOOK - Update sensor information
        self.sensor.update(traffic_cars)


        # 2. THINK - Brain decision
        decision = self.brain.decide(
            self.sensor.readings
        )

        print(decision)


        # 3. ACT - AI movement
        if self.ai_mode:
            decision=self.brain.decide(self.sensor.readings)
            print(decision)
            if decision == "LEFT":
                self.x -= self.speed

            if decision == "RIGHT":
                self.x += self.speed


        # Keyboard control (for testing)
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.x -= self.speed

        if keys[pygame.K_RIGHT]:
            self.x += self.speed

        if keys[pygame.K_UP]:
            self.y -= self.speed

        if keys[pygame.K_DOWN]:
            self.y += self.speed


        # Screen boundaries
        if self.x < 0:
            self.x = 0

        if self.x > 800 - self.width:
            self.x = 800 - self.width

        if self.y < 0:
            self.y = 0

        if self.y > 600 - self.height:
            self.y = 600 - self.height


        # Road boundaries
        if self.x < 250:
            self.x = 250

        if self.x + self.width > 550:
            self.x = 550 - self.width