class Circle:
  pi = 3.14
  def area(self, radius):
    return self.pi * radius ** 2

circle = Circle()

pizza_area = circle.area(6)
teaching_table_area = circle.area(18)
round_room_area = circle.area(11460 / 2)




class Circles:
    pi = 3.14
    
    def __init__(self, diameter):
        self.diameter = diameter
        print("New circle with diameter: " + str(self.diameter))

# Create a circle teaching_table with diameter 36
teaching_table = Circles(36)
