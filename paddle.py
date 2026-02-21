from turtle import Turtle

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.penup()
        self.goto(0, -300)
        self.shapesize(1, 5)
        self.moving_right = False
        self.moving_left = False

    def start_moving_right(self):
        self.moving_right = True

    def stop_moving_right(self):
        self.moving_right = False

    def start_moving_left(self):
        self.moving_left = True

    def stop_moving_left(self):
        self.moving_left = False

    def move(self):
        if self.moving_right and self.xcor() < 250:
            self.setx(self.xcor() + 15) 
        if self.moving_left and self.xcor() > -250:
            self.setx(self.xcor() - 15)