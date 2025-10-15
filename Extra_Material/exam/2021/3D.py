class Car:
    
    def __init__(make, max_speed):
        self.make = make
        self.speed = max_speed
        self.distance = 0 # new car, no distance covered
        
    def drive(dist):
        self.distance = self.distance + dist 
        
    def __str__():
        return f'<{self.make}, {self.speed}, {self.distance}>'


