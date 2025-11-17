class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom  # Elevator starts at the bottom

    def floor_up(self):
        if self.current_floor < self.top:
            self.current_floor += 1
            print(f"Elevator is now at floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom:
            self.current_floor -= 1
            print(f"Elevator is now at floor {self.current_floor}")

    def go_to_floor(self, target_floor):
        print(f"\nMoving to floor {target_floor}...")

        # Move up
        while self.current_floor < target_floor:
            self.floor_up()

        # Move down
        while self.current_floor > target_floor:
            self.floor_down()


class Building:
    def __init__(self, bottom, top, num_elevators):
        self.elevators = []  # list that will store elevator objects

        # Create the required number of elevators
        for _ in range(num_elevators):
            self.elevators.append(Elevator(bottom, top))

    def run_elevator(self, elevator_number, destination_floor):
        print(f"\nRunning elevator {elevator_number}...")
        elevator = self.elevators[elevator_number - 1]  # elevators numbered from 1
        elevator.go_to_floor(destination_floor)


# Create a building with floors 1–10 and 3 elevators
b = Building(1, 10, 3)

# Run elevator 1 to floor 7
b.run_elevator(1, 7)

# Run elevator 2 to floor 4
b.run_elevator(2, 4)

# Bring elevator 1 back to the bottom floor
b.run_elevator(1, 1)

