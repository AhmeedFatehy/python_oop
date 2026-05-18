class Car:
    def __init__(self, name, fuelRate, velocity):
        self.name = name
        self.fuelRate = fuelRate
        self.velocity = velocity

    def run(self, velocity, distance):
        self.velocity = velocity
        if self.fuelRate <= 0:
            return f"{self.name} has no fuel to run."
        
        time_to_run = distance / velocity
        fuel_consumed = time_to_run * 10
        
        if fuel_consumed >= self.fuelRate:
            self.fuelRate = 0
            remaining_distance = distance - (velocity * (self.fuelRate / 10))
            return f"{self.name} ran out of fuel after covering {distance - remaining_distance:.2f} km. Remaining distance: {remaining_distance:.2f} km."
        else:
            remain = distance - self.fuelRate
            self.fuelRate = 0
            self.stop(remain)

    def stop(self, remain_distance=0):
        self.velocity = 0
        if remain_distance == 0:
            print(f"You have arrived at the destination. Remaining distance: 0")
        else:
            print(f"Car stopped. Remaining distance: {remain_distance}")