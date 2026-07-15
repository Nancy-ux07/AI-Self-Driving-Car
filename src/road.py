from PIL.ImageChops import screen
import pygame

class Road:

    def __init__(self):
        self.x = 250
        self.y = 0
        self.width = 300
        self.height = 600
        self.color = (80, 80, 80)
        self.lanes = 3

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

            pygame.draw.line(
                screen,
                (255, 255, 255),
                (line_x, self.y),
                (line_x, self.y + self.height),
                5
        )