class Dog:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def display(self):
        print("This dog name is", self.name)
        print("This dog color is", self.color)
        print("Program terminated")

d1 = Dog("Tony", "Red")
d1.display()