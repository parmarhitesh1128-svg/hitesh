'''class Rectangle:
    def _init_(self, length, width):
        """
        Initializes a new instance of the Rectangle class.

        :param length: Length of the rectangle (must be a positive number).
        :param width: Width of the rectangle (must be a positive number).
        """
        self.set_length(length)
        self.set_width(width)

    def set_length(self, length):
        """
        Sets the length of the rectangle.

        :param length: Length of the rectangle (must be a positive number).
        :raises ValueError: If length is not a positive number.
        """
        if length <= 0:
            raise ValueError("Length must be a positive number.")
        self._length = length

    def set_width(self, width):
        """
        Sets the width of the rectangle.

        :param width: Width of the rectangle (must be a positive number).
        :raises ValueError: If width is not a positive number.
        """
        if width <= 0:
            raise ValueError("Width must be a positive number.")
        self._width = width

    def get_length(self):
        """
        Returns the length of the rectangle.

        :return: Length of the rectangle.
        """
        return self._length

    def get_width(self):
        """
        Returns the width of the rectangle.

        :return: Width of the rectangle.
        """
        return self._width

    def compute_area(self):
        """
        Computes the area of the rectangle.

        :return: Area of the rectangle.
        """
        return self._length * self._width

    def _str_(self):
        """
        Returns a string representation of the rectangle.

        :return: String representation of the rectangle.
        """
        return f"Rectangle(length={self._length}, width={self._width}, area={self.compute_area()})"

    def _eq_(self, other):
        """
        Compares two rectangles for equality based on their area.

        :param other: Another Rectangle object to compare with.
        :return: True if areas are equal, False otherwise.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.compute_area() == other.compute_area()

    def _lt_(self, other):
        """
        Compares two rectangles to see if the current rectangle is smaller.

        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is less than the other's area.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.compute_area() < other.compute_area()

    def _le_(self, other):
        """
        Compares two rectangles to see if the current rectangle is smaller or equal.

        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is less than or equal to the other's area.
        """
        return self < other or self == other

    def _gt_(self, other):
        """
        Compares two rectangles to see if the current rectangle is larger.

        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is greater than the other's area.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.compute_area() > other.compute_area()

    def _ge_(self, other):
        """
        Compares two rectangles to see if the current rectangle is larger or equal.

        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is greater than or equal to the other's area.
        """
        return self > other or self == other

# Example usage
if _name_ == "_main_":
    try:
        rect1 = Rectangle(5, 10)
        rect2 = Rectangle(3, 15)

        print(rect1)  # Output: Rectangle(length=5, width=10, area=50)
        print(rect2)  # Output: Rectangle(length=3, width=15, area=45)

        print(f"Area of rect1: {rect1.compute_area()}")  # Output: Area of rect1: 50
        print(f"Area of rect2: {rect2.compute_area()}")  # Output: Area of rect2: 45

        # Comparison
        print(f"Is rect1 equal to rect2? {rect1 == rect2}")  # Output: False
        print(f"Is rect1 larger than rect2? {rect1 > rect2}")  # Output: True

    except ValueError as e:'''
 







class Rectangle:
    def __init__(self, length, width):
        """ Initializes a new instance of the Rectangle class.
        :param length: Length of the rectangle (must be a positive number).
        :param width: Width of the rectangle (must be a positive number).
        """
        self.set_length(length)
        self.set_width(width)

    def set_length(self, length):
        """ Sets the length of the rectangle.
        :param length: Length of the rectangle (must be a positive number).
        :raises ValueError: If length is not a positive number.
        """
        if length <= 0:
            raise ValueError("Length must be a positive number.")
        self._length = length

    def set_width(self, width):
        """ Sets the width of the rectangle.
        :param width: Width of the rectangle (must be a positive number).
        :raises ValueError: If width is not a positive number.
        """
        if width <= 0:
            raise ValueError("Width must be a positive number.")
        self._width = width

    def get_length(self):
        """ Returns the length of the rectangle.
        :return: Length of the rectangle.
        """
        return self._length

    def get_width(self):
        """ Returns the width of the rectangle.
        :return: Width of the rectangle.
        """
        return self._width

    def compute_area(self):
        """ Computes the area of the rectangle.
        :return: Area of the rectangle.
        """
        return self._length * self._width

    def __str__(self):
        """ Returns a string representation of the rectangle.
        :return: String representation of the rectangle.
        """
        return f"Rectangle(length={self._length}, width={self._width}, area={self.compute_area()})"

    def __eq__(self, other):
        """ Compares two rectangles for equality based on their area.
        :param other: Another Rectangle object to compare with.
        :return: True if areas are equal, False otherwise.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.compute_area() == other.compute_area()

    def __lt__(self, other):
        """ Compares two rectangles to see if the current rectangle is smaller.
        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is less than the other's area.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.compute_area() < other.compute_area()

    def __le__(self, other):
        """ Compares two rectangles to see if the current rectangle is smaller or equal.
        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is less than or equal to the other's area.
        """
        return self < other or self == other

    def __gt__(self, other):
        """ Compares two rectangles to see if the current rectangle is larger.
        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is greater than the other's area.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.compute_area() > other.compute_area()

    def __ge__(self, other):
        """ Compares two rectangles to see if the current rectangle is larger or equal.
        :param other: Another Rectangle object to compare with.
        :return: True if the current rectangle's area is greater than or equal to the other's area.
        """
        return self > other or self == other


