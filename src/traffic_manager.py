from traffic import TrafficCar


class TrafficManager:

    def __init__(self):

        self.cars = [
            TrafficCar(280, 0),
            TrafficCar(380, -200),
            TrafficCar(480, -400)
        ]

    def move(self):

        for car in self.cars:
            car.move()

    def draw(self, screen):

        for car in self.cars:
            car.draw(screen)

    def get_cars(self):

        return self.cars