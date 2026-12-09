"""
file: testshapes.py

Builds shapes using the models from shapes.py,
onto the screen
"""

import turtle

from shapes import Line, Circle, Rectangle


def main():
    turtle.setup(width = 1000, height = 600,
                 startx = 0, starty = 0)
    shapes = [
        Rectangle(-400, -200, 240, 120, "black"),
        Rectangle(-240, -200, 30, 60, "blue"),
        Line(-400, -80, -350, -30, "red"),
        Line(-160, -80, -210, -30, "red"),
        Line(-210, -30, -350, -30, "red"),
        
        Circle(200, -50, 20, "black"),
        Line(200, -70, 200, -200, "black"),
        Line(150, -100, 250, -100, "black"),
        Line(200, -200, 140, -240, "black"),
        Line(200, -200, 260, -240, "black")
    ]
    
    for shape in shapes:
        shape.draw()
    
    turtle.done()

if __name__ == "__main__":
    main()