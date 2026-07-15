import pygame

class TrafficCar:

    def __init__(self, x, y):
        self.width = 40
        self.height = 70

        self.x = x
        self.y = y

        self.color = (0, 0, 255)

        self.speed = 1

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.width, self.height)
        )
    def get_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def move(self):
        self.y += self.speed
        if self.y>600:
            self.y = -self.height