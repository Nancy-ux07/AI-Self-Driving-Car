from traffic import TrafficCar
import random


class TrafficManager:

    def __init__(self):
        self.lanes = [280, 380, 480]

        self.spawn_timer = 0
        self.spawn_delay = 120

        self.cars = [
            TrafficCar(280, -300),
            TrafficCar(380, -600),
            TrafficCar(480, -900)
        ]

    def move(self):

        # Move all traffic cars (ONLY ONCE)
        for car in self.cars:
            car.move(self)

        # Remove cars that leave the screen
        self.cars = [
            car for car in self.cars
            if car.y < 700
        ]

        # Spawn timer
        self.spawn_timer += 1

        if self.spawn_timer >= self.spawn_delay:

            self.spawn_timer = 0

            lane = random.choice(self.lanes)

            if self.lane_is_free(lane):
                self.cars.append(
                    TrafficCar(lane, -100)
                )

    def lane_is_free(self, lane):

        for car in self.cars:

            # Check the lane the car is moving toward
            if car.target_lane == lane and car.y < 150:
                return False

        return True

    def lane_change_is_safe(self, lane, y):

        for car in self.cars:

            if car.target_lane == lane:

                if abs(car.y - y) < 120:
                    return False

        return True

    def draw(self, screen):

        for car in self.cars:
            car.draw(screen)

    def get_cars(self):
        return self.cars