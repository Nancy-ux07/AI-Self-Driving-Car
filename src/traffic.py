import pygame
import random


class TrafficCar:

    def __init__(self, x, y):
        self.width = 40
        self.height = 70

        self.x = x
        self.y = y

        self.target_lane = x
        self.lane_change_speed = 1

        self.speed = random.randint(1, 2)

        self.color = (0, 0, 255)

        self.lanes = [280, 380, 480]

        self.change_timer = 0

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

    def move(self, traffic_manager):

        # Move forward
        self.y += self.speed

        # Count frames
        self.change_timer += 1

        # Decide whether to change lane
        if self.change_timer >= 120:

            self.change_timer = 0

            if random.random() < 0.3:

                current_index = self.lanes.index(self.target_lane)

                possible_lanes = []

                if current_index > 0:
                    possible_lanes.append(self.lanes[current_index - 1])

                if current_index < len(self.lanes) - 1:
                    possible_lanes.append(self.lanes[current_index + 1])

                if possible_lanes:

                    new_lane = random.choice(possible_lanes)

                    if traffic_manager.lane_change_is_safe(new_lane, self.y):
                        self.target_lane = new_lane

        # Smooth lane changing
        distance = self.target_lane - self.x

        if abs(distance) <= self.lane_change_speed:
            self.x = self.target_lane

        elif distance > 0:
            self.x += self.lane_change_speed

        else:
            self.x -= self.lane_change_speed

        # Reset when off-screen
        if self.y > 600:
            self.y = -self.height