class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0


def main():
    # Create a new car
    car = Car("ABC-123", 142)

    # Print all properties
    print("Car Properties:")
    print("Registration Number:", car.registration_number)
    print("Maximum Speed:", car.max_speed, "km/h")
    print("Current Speed:", car.current_speed, "km/h")
    print("Travelled Distance:", car.travelled_distance, "km")


# Run the main program
if __name__ == "__main__":
    main()