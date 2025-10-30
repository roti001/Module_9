import random

class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        self.current_speed = self.current_speed + speed_change
        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance = self.travelled_distance + self.current_speed * hours


def main():
    # Create 10 cars with random maximum speed
    cars = []
    for i in range(1, 11):
        max_speed = random.randint(100, 200)
        car = Car("ABC-" + str(i), max_speed)
        cars.append(car)

    # Simulate race for 5 hours
    for hour in range(1, 6):
        print("Hour", hour)
        for car in cars:
            speed_change = random.randint(-10, 15)  # Random speed change
            car.accelerate(speed_change)
            car.drive(1)
            print(car.registration_number, "Speed:", car.current_speed, "Distance:", car.travelled_distance)
        print()

    # Find winner
    winner = cars[0]
    for car in cars:
        if car.travelled_distance > winner.travelled_distance:
            winner = car

    print("Winner is", winner.registration_number, "with distance", winner.travelled_distance)


if __name__ == "__main__":
    main()