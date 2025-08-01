class Robot:
    def __init__(self, name, model, year):
        self.name = name
        self.model = model
        self.year = year

    def introduce(self):
        print(f"Hello, I am {self.name}.")
        print(f"I am a {self.model} model.")
        print(f"I was created in {self.year}.")

my_robot = Robot("RoboBuddy", "NB-999", 2025)

my_robot.introduce()