class Brain:

    def __init__(self):
        pass


    def decide(self, readings):

        left = readings[0]
        center_left = readings[1]
        center = readings[2]
        center_right = readings[3]
        right = readings[4]


        # Obstacle in front
        if center is not None:

            # Check left side
            if left is None:
                return "LEFT"

            # Check right side
            if right is None:
                return "RIGHT"


        # No danger
        return "FORWARD"