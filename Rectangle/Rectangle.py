class rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width
    
rect = rectangle(5,7)
print("Rectangle Area: ", rect.area())