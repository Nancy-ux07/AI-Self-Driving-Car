from traffic import TrafficCar
import random


class TrafficManager:

    def __init__(self):
        self.lanes = [280, 380, 480]

        self.spawn_timer = 0
        self.spawn_delay = 120

        self.cars = [
            TrafficCar(280, 0),
            TrafficCar(380, -200),
            TrafficCar(480, -400)
        ]

    def move(self):

        # Move all traffic cars
        for car in self.cars:
            car.move()

        # Increase timer
        self.spawn_timer += 1

        # Time to spawn a new car?
        if self.spawn_timer >= self.spawn_delay:

            lane = random.choice(self.lanes)

            if self.lane_is_free(lane):
                self.cars.append(
                    TrafficCar(lane, -100)
                )

            self.spawn_timer = 0
            self.cars = [
                car for car in self.cars
                if car.y < 700
            ]

    def lane_is_free(self, lane):

        for car in self.cars:

            if car.x == lane and car.y < 150:
                return False

        return True

    def draw(self, screen):

        for car in self.cars:
            car.draw(screen)

    def get_cars(self):

        return self.cars