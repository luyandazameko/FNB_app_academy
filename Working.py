class Cat:

    def __init__(self, name, color):
        self.name = name
        self.color = color

    def meow(self):
        print(f"Meow  my name is {self.name}")

    def jump(self, value):
        print(f"The {self.color} cat jumps {value} meters high")


def demo():
    cat1 = Cat("sussie", "black")

    cat2 = Cat("Bob", "orange")

    cat3 = Cat("JOHN", "purple")

    cat1.meow()
    cat2.meow()

    cat1.name = "Tiffany"

    cat2.color = "white"

    cat1.meow()
    cat2.meow()

    cat1.jump(2)
    cat2.jump(3)
    cat3.jump(1)

demo()