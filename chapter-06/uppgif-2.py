class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


def get_dimension(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Måttet måste vara större än 0.")
                continue

            return value

        except ValueError:
            print("Ange ett giltigt tal.")


length = get_dimension("Ange rektangelns längd: ")
width = get_dimension("Ange rektangelns bredd: ")

rectangle = Rectangle(length, width)

print(f"Area: {rectangle.area():g}")
print(f"Omkrets: {rectangle.perimeter():g}")