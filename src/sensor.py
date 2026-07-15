import pygame
import math


class Sensor:

    def __init__(self, car):
        self.car = car

        self.ray_count = 5
        self.ray_length = 150

        self.rays = []
        self.readings = []


    def update(self, traffic_cars):

        self.rays = []
        self.readings = []

        for i in range(self.ray_count):

            angle = -math.pi/2 + (i/(self.ray_count-1))*math.pi

            start_x = self.car.x + self.car.width / 2
            start_y = self.car.y

            end_x = start_x + math.cos(angle) * self.ray_length
            end_y = start_y + math.sin(angle) * self.ray_length

            ray = (
                (start_x, start_y),
                (end_x, end_y)
            )

            # Store ray
            self.rays.append(ray)

            # Check collision for this ray
            reading = self.check_collision(
                ray,
                traffic_cars
            )

            self.readings.append(reading)


        print(self.readings)


    def distance(self, x1, y1, x2, y2):

        return math.sqrt(
            (x2 - x1) ** 2 +
            (y2 - y1) ** 2
        )


    def check_collision(self, ray, traffic_cars):

        for car in traffic_cars:

            car_center_x = car.x + car.width / 2
            car_center_y = car.y + car.height / 2
            car_rect=car.get_rect()
            ray_end_x = ray[1][0]
            ray_end_y = ray[1][1]

            if car_rect.collidepoint(ray_end_x, ray_end_y):

                return self.distance(
                    ray[0][0],
                    ray[0][1],
                    ray_end_x,
                    ray_end_y
                )

        return None


    def draw(self, screen):

        for i, ray in enumerate(self.rays):

            color = (255, 255, 0)  # Yellow = nothing detected

            if self.readings[i] is not None:
                color = (255, 0, 0)  # Red = object detected


            pygame.draw.line(
                screen,
                color,
                ray[0],
                ray[1],
                3
            )