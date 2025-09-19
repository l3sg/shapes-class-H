from abc import ABC, abstractmethod
import math

# ===============================
# BasicShape (abstract base class)
# ===============================
class BasicShape(ABC):
    def __init__(self, name: str = "Shape"):
        self._area: float = 0.0
        self._name: str = name

    # name property
    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("name must be a string")
        self._name = value

    # area property
    @property
    def area(self) -> float:
        return self._area

    @area.setter
    def area(self, value: float) -> None:
        if not isinstance(value, (int, float)):
            raise TypeError("area must be a number")
        if value < 0:
            raise ValueError("area cannot be negative")
        self._area = float(value)

    @abstractmethod
    def calc_area(self) -> None:
        pass


# ===============================
# Circle class
# ===============================
class Circle(BasicShape):
    def __init__(self, x: float, y: float, r: float, n: str = "Circle"):
        super().__init__(n)
        self._x_center = float(x)
        self._y_center = float(y)
        self._radius = float(r)
        self.calc_area()

    @property
    def x_center(self) -> float:
        return self._x_center

    @property
    def y_center(self) -> float:
        return self._y_center

    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        if value <= 0:
            raise ValueError("radius must be positive")
        self._radius = float(value)
        self.calc_area()

    def calc_area(self) -> None:
        self.area = math.pi * (self._radius ** 2)

    def __str__(self) -> str:
        return f"{self.name}(center=({self._x_center},{self._y_center}), r={self._radius})"


# ===============================
# Rectangle class
# ===============================
class Rectangle(BasicShape):
    def __init__(self, l: float, w: float, n: str = "Rectangle"):
        super().__init__(n)
        self._length = float(l)
        self._width = float(w)
        if self._length <= 0 or self._width <= 0:
            raise ValueError("length and width must be positive")
        self.calc_area()

    @property
    def length(self) -> float:
        return self._length

    @length.setter
    def length(self, value: float) -> None:
        if value <= 0:
            raise ValueError("length must be positive")
        self._length = float(value)
        self.calc_area()

    @property
    def width(self) -> float:
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        if value <= 0:
            raise ValueError("width must be positive")
        self._width = float(value)
        self.calc_area()

    def calc_area(self) -> None:
        self.area = self._length * self._width

    def __str__(self) -> str:
        return f"{self.name}(L={self._length}, W={self._width})"


# ===============================
# Square class
# ===============================
class Square(Rectangle):
    def __init__(self, s: float, n: str = "Square"):
        self._side = float(s)
        if self._side <= 0:
            raise ValueError("side must be positive")
        super().__init__(s, s, n)
        self.name = n

    @property
    def side(self) -> float:
        return self._side

    @side.setter
    def side(self, value: float) -> None:
        if value <= 0:
            raise ValueError("side must be positive")
        self._side = float(value)
        self.length = self._side
        self.width = self._side

    def __str__(self) -> str:
        return f"{self.name}(side={self._side})"


# ===============================
# Test Program
# ===============================
def main():
    shapes = [
        Rectangle(10, 20, "Rectangle_1"),
        Rectangle(30, 20, "Rectangle_2"),
        Circle(0, 0, 4, "Circle_1"),
        Circle(1, 1, 9, "Circle_2"),
        Square(10, "Square"),
    ]

    print("--- Polymorphism check ---")
    for shp in shapes:
        print(f"{shp.name} Area = {shp.area:.5f}")

    print("--- Getter/setter check")
    # Circle test
    c1 = next(s for s in shapes if s.name == "Circle_1")
    print(f"{c1.name} Current: {c1.radius:g} {c1.area:.5f}")
    c1.radius *= 2
    print(f"{c1.name} Doubled: {c1.radius:g} {c1.area:.5f}")

    # Rectangle test
    r1 = next(s for s in shapes if s.name == "Rectangle_1")
    print(f"{r1.name} Current: {r1.length:g} {r1.width:g} {r1.area:.5f}")
    r1.length *= 2
    r1.width *= 2
    print(f"{r1.name} Doubled: {r1.length:g} {r1.width:g} {r1.area:.5f}")

    # Square test
    sq = next(s for s in shapes if s.name == "Square")
    print(f"{sq.name} Current: {sq.side:g} {sq.area:.5f}")
    sq.side *= 2
    print(f"{sq.name} Doubled: {sq.side:g} {sq.area:.5f}")

if __name__ == "__main__":
    main()
