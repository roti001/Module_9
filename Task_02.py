class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        # Change the current speed
        self.current_speed = self.current_speed + speed_change

        # Make sure speed is not above max speed
        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed

        # Make sure speed is not below 0
        if self.current_speed < 0:
            self.current_speed = 0


def main():
    # Create a new car
    car = Car("ABC-123", 142)

    # Print initial properties
    print("Initial Car Properties:")
    print("Registration Number:", car.registration_number)
    print("Maximum Speed:", car.max_speed, "km/h")
    print("Current Speed:", car.current_speed, "km/h")
    print("Travelled Distance:", car.travelled_distance, "km")
    print()

    # Accelerate in steps
    car.accelerate(30)
    car.accelerate(70)
    car.accelerate(50)
    print("Current speed after acceleration:", car.current_speed, "km/h")

    # Emergency brake
    car.accelerate(-200)
    print("Speed after emergency brake:", car.current_speed, "km/h")


if __name__ == "__main__":
    main()