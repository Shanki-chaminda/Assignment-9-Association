class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom  # Elevator starts at bottom floor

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


# Create an elevator from floor 1 to 10
h = Elevator(1, 10)

# Move elevator to floor 5
h.go_to_floor(5)

# Move back to the bottom floor
h.go_to_floor(h.bottom)

