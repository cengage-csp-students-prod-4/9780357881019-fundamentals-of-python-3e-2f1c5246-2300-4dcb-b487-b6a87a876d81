"""
file: shapes.py

a module to create various shapes of different colors
using a tutle object
"""
import turtle


class Shape():
    """
    Creates a shape using a turtle
    """

    def __init__(self, color):
        self.color = color
        self.turtle = turtle.Turtle()
        self.turtle.hideturtle()

    def draw(self):
        pass


class Line(Shape):
    """
    Draws a line starting at (x1, y1)
    and ending at (x2, y2)
    """

    def __init__(self, x1, y1, x2, y2, color):
        Shape.__init__(self, color)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def draw(self):
        self.turtle.penup()
        self.turtle.goto(self.x1, self.y1)
        self.turtle.pendown()
        self.turtle.pencolor(self.color)
        self.turtle.goto(self.x2, self.y2)


class Circle(Shape):
    """
    Draws a circle with it's center at (x. y)
    """

    def __init__(self, x, y, radius, color):
        Shape.__init__(self, color)
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self):
        self.turtle.penup()
        self.turtle.goto(self.x, self.y - self.radius)
        self.turtle.setheading(0)
        self.turtle.pendown()
        self.turtle.pencolor(self.color)
        self.turtle.circle(self.radius)


class Rectangle(Shape):
    """
    Draws a rectangle starting at it's Bottom-Left corner
    which is at (x, y)
    """

    def __init__(self, x, y, width, height, color):
        Shape.__init__(self, color)
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def draw(self):
        self.turtle.penup()
        self.turtle.goto(self.x, self.y)
        self.turtle.pendown()
        self.turtle.color(self.color)
        self.turtle.goto(self.x + self.width, self.y)
        self.turtle.goto(self.x + self.width, self.y + self.height)
        self.turtle.goto(self.x, self.y + self.height)
        self.turtle.goto(self.x, self.y)
