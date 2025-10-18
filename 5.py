class Transport:
    def __init__(self, speed, capacity):
        self.speed = speed
        self.capacity = capacity

    def travel_time(self, distance):
        if self.speed <= 0:
            raise ValueError("Скорость должна быть больше нуля.")
        return distance / self.speed


class Bus(Transport):
    pass


class Train(Transport):
    pass


class Airplane(Transport):
    def travel_time(self, distance):
        return super().travel_time(distance) * 0.8


bus = Bus(speed=60, capacity=50)
train = Train(speed=120, capacity=200)
airplane = Airplane(speed=800, capacity=180)

distance = 600

print(f"{bus.travel_time(distance):.2f}")
print(f"{train.travel_time(distance):.2f}")
print(f"{airplane.travel_time(distance):.2f}")