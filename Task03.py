class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom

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
        while self.current_floor < target_floor:
            self.floor_up()
        while self.current_floor > target_floor:
            self.floor_down()


class Building:
    def __init__(self, bottom, top, num_elevators):
        self.elevators = []
        for _ in range(num_elevators):
            self.elevators.append(Elevator(bottom, top))

    def run_elevator(self, elevator_number, destination_floor):
        print(f"\nRunning elevator {elevator_number}...")
        elevator = self.elevators[elevator_number - 1]
        elevator.go_to_floor(destination_floor)

    def fire_alarm(self):
        print("\n FIRE ALARM! Moving all elevators to the bottom floor!")
        for i, elevator in enumerate(self.elevators, start=1):
            print(f"\nElevator {i} going to bottom floor...")
            elevator.go_to_floor(elevator.bottom)
        print("\nAll elevators are now at the bottom floor. ")


b = Building(1, 10, 3)

# Move some elevators first
b.run_elevator(1, 7)
b.run_elevator(2, 4)

# Fire alarm triggered
b.fire_alarm()
