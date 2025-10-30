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
    car = Car("ABC-123", 142)

    # Accelerate
    car.accelerate(30)
    car.accelerate(70)
    car.accelerate(50)
    print("Current speed after acceleration:", car.current_speed)

    # Emergency brake
    car.accelerate(-200)
    print("Speed after emergency brake:", car.current_speed)

    # Set for drive example
    car.current_speed = 60
    car.travelled_distance = 2000
    car.drive(1.5)
    print("Travelled distance after 1.5 hours:", car.travelled_distance)


if __name__ == "__main__":
    main()