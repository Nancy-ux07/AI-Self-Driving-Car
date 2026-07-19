import pygame
from settings import GAME_SPEED
class Road:

    def __init__(self):
        self.x = 250
        self.y = 0
        self.width = 300
        self.height = 600
        self.color = (80, 80, 80)
        self.lanes = 3
        self.line_offset=0
        self.speed=GAME_SPEED
    def update(self):

        self.line_offset += self.speed

        if self.line_offset >= 40:
            self.line_offset = 0
    def draw(self, screen):

    # Draw road
        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.width, self.height)
    )

    # Draw lane lines
        lane_width = self.width / self.lanes

        for i in range(1, self.lanes):

            line_x = self.x + i * lane_width

            y = -40 + self.line_offset

            while y < self.height:

                pygame.draw.rect(
                    screen,
                    (255, 255, 255),
                    (line_x - 2, y, 4, 25)
                )

                y += 40